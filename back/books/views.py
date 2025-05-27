from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import BookSerializer, CategorySerializer, BookDetailSerializer
from .models import Book, Category, TagRating
from django.db.models import Q, Count
from django.db import models
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

# Recombee 클라이언트 초기화
RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
recombee_client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

# Create your views here.

# 카테고리가 있는 경우, 해당 카테고리만 필터링
# 검색 기능 추가: search_type과 search_query 파라미터 지원
@api_view(['GET'])
def book_list(request):
    category_id = request.GET.get('category')
    search_type = request.GET.get('search_type', 'all')  # all, title, author, description
    search_query = request.GET.get('search_query', '')
    
    books = Book.objects.select_related('author')
    
    # 카테고리 필터링
    if category_id:
        books = books.filter(category__id=category_id)
    
    # 검색 기능
    if search_query:
        if search_type == 'title':
            books = books.filter(title__icontains=search_query)
        elif search_type == 'author':
            books = books.filter(author__name__icontains=search_query)
        elif search_type == 'description':
            books = books.filter(description__icontains=search_query)
        elif search_type == 'all':
            books = books.filter(
                Q(title__icontains=search_query) |
                Q(author__name__icontains=search_query) |
                Q(description__icontains=search_query)
            )
    
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_detail(request, pk):
    try:
        book = Book.objects.select_related('author').get(pk=pk)
    except Book.DoesNotExist:
        return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)

    serializer = BookDetailSerializer(book)
    return Response(serializer.data)

@api_view(['POST'])
def sync_books_to_recombee(request):
    """
    모든 책 데이터를 Recombee에 동기화
    """
    try:
        books = Book.objects.select_related('author', 'category').all()
        
        # 아이템 속성 설정
        recombee_client.send(AddItemProperty('title', 'string'))
        recombee_client.send(AddItemProperty('author', 'string'))
        recombee_client.send(AddItemProperty('description', 'string'))
        recombee_client.send(AddItemProperty('category', 'string'))
        recombee_client.send(AddItemProperty('publisher', 'string'))
        recombee_client.send(AddItemProperty('tags', 'set'))
        
        # 책 데이터 추가
        for book in books:
            # 책의 태그 정보 수집
            tag_ratings = TagRating.objects.filter(book=book).select_related('tag')
            tags = list(set([rating.tag.name for rating in tag_ratings]))
            
            item_id = str(book.id)
            
            # 아이템 추가
            recombee_client.send(AddItem(item_id))
            
            # 아이템 속성 설정
            recombee_client.send(SetItemValues(
                item_id,
                {
                    'title': book.title,
                    'author': book.author.name,
                    'description': book.description[:500],  # 설명 길이 제한
                    'category': book.category.name,
                    'publisher': book.publisher,
                    'tags': tags
                }
            ))
        
        return Response({
            'message': f'{books.count()}개의 책이 Recombee에 동기화되었습니다.',
            'count': books.count()
        })
        
    except Exception as e:
        logger.error(f"Recombee 동기화 오류: {str(e)}")
        return Response({
            'error': f'동기화 중 오류가 발생했습니다: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def sync_user_interactions(request):
    """
    사용자 태그 평가를 Recombee에 동기화
    """
    try:
        tag_ratings = TagRating.objects.select_related('user', 'book', 'tag').all()
        
        # 사용자 추가 및 상호작용 데이터 동기화
        for rating in tag_ratings:
            user_id = str(rating.user.id)
            item_id = str(rating.book.id)
            
            # 사용자 추가
            try:
                recombee_client.send(AddUser(user_id))
            except:
                pass  # 이미 존재하는 사용자는 무시
            
            # 태그 평가를 상호작용으로 추가 (가중치 적용)
            recombee_client.send(AddRating(
                user_id, 
                item_id, 
                rating=1.0,  # 태그를 선택했다는 것은 긍정적 평가
                timestamp=rating.created_at.timestamp()
            ))
        
        return Response({
            'message': f'{tag_ratings.count()}개의 사용자 상호작용이 동기화되었습니다.',
            'count': tag_ratings.count()
        })
        
    except Exception as e:
        logger.error(f"사용자 상호작용 동기화 오류: {str(e)}")
        return Response({
            'error': f'동기화 중 오류가 발생했습니다: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
def get_recommendations(request):
    """
    하이브리드 추천 시스템: 콘텐츠 기반 + 협업 필터링
    """
    try:
        user_id = request.user.id if request.user.is_authenticated else None
        count = int(request.GET.get('count', 10))
        
        if user_id:
            # 로그인한 사용자에게 하이브리드 추천
            recommended_book_ids = []
            
            # 1단계: 개인화된 추천 (협업 필터링) - 다양성 강화
            try:
                collaborative_recommendations = recombee_client.send(
                    RecommendItemsToUser(
                        str(user_id),
                        count // 2,  # 전체의 절반을 협업 필터링으로
                        return_properties=True,
                        included_properties=['title', 'author', 'description', 'category', 'publisher', 'tags', 'rating'],
                        # 다양성 증가 - 다른 장르/작가의 책도 추천
                        diversity=0.4,
                        # 콘텐츠 기반 요소 결합
                        cascade_create=True
                    )
                )
                
                collaborative_ids = [int(rec['id']) for rec in collaborative_recommendations['recomms']]
                recommended_book_ids.extend(collaborative_ids)
                
                logger.info(f"협업 필터링 추천: {len(collaborative_ids)}개")
                
            except Exception as e:
                logger.warning(f"협업 필터링 추천 실패: {str(e)}")
            
            # 2단계: 콘텐츠 기반 추천 - 사용자 선호도 기반 필터링
            try:
                # 사용자가 최근에 평가한 책들 분석
                recent_ratings = TagRating.objects.filter(
                    user_id=user_id
                ).select_related('book', 'book__category', 'book__author').order_by('-created_at')[:5]
                
                if recent_ratings:
                    # 사용자 선호 카테고리와 작가 추출
                    preferred_categories = list(set([rating.book.category.name for rating in recent_ratings]))
                    preferred_authors = list(set([rating.book.author.name for rating in recent_ratings]))
                    
                    content_based_ids = []
                    
                    # 선호 카테고리에서 고평점 책 추천
                    for category in preferred_categories[:3]:  # 상위 3개 카테고리
                        try:
                            # 카테고리 기반 필터와 평점 기준
                            category_filter = f"'category' == \"{category}\" and 'rating' >= 4.0"
                            
                            similar_items = recombee_client.send(
                                RecommendItemsToUser(
                                    str(user_id),
                                    3,  # 카테고리당 3개
                                    return_properties=True,
                                    included_properties=['title', 'author', 'description', 'category', 'publisher', 'rating'],
                                    filter=category_filter,
                                    diversity=0.3,  # 카테고리 내에서도 다양성
                                    # 이미 추천된 것 제외
                                    excluded_items=[str(book_id) for book_id in recommended_book_ids]
                                )
                            )
                            
                            category_ids = [int(rec['id']) for rec in similar_items['recomms']]
                            content_based_ids.extend(category_ids)
                            
                        except Exception as cat_error:
                            logger.warning(f"카테고리 {category} 추천 실패: {str(cat_error)}")
                    
                    # 선호 작가의 다른 책 추천
                    for author in preferred_authors[:2]:  # 상위 2명 작가
                        try:
                            author_filter = f"'author' == \"{author}\""
                            
                            author_items = recombee_client.send(
                                RecommendItemsToUser(
                                    str(user_id),
                                    2,  # 작가당 2개
                                    return_properties=True,
                                    included_properties=['title', 'author', 'description', 'category', 'publisher', 'rating'],
                                    filter=author_filter,
                                    diversity=0.2,  # 작가 내에서는 유사성 중시
                                    excluded_items=[str(book_id) for book_id in recommended_book_ids + content_based_ids]
                                )
                            )
                            
                            author_ids = [int(rec['id']) for rec in author_items['recomms']]
                            content_based_ids.extend(author_ids)
                            
                        except Exception as auth_error:
                            logger.warning(f"작가 {author} 추천 실패: {str(auth_error)}")
                    
                    # 중복 제거
                    unique_content_ids = []
                    for book_id in content_based_ids:
                        if book_id not in recommended_book_ids and book_id not in unique_content_ids:
                            unique_content_ids.append(book_id)
                    
                    # 나머지 슬롯을 콘텐츠 기반으로 채우기
                    remaining_slots = count - len(recommended_book_ids)
                    recommended_book_ids.extend(unique_content_ids[:remaining_slots])
                    
                    logger.info(f"콘텐츠 기반 추천: {len(unique_content_ids[:remaining_slots])}개")
                
            except Exception as e:
                logger.warning(f"콘텐츠 기반 추천 실패: {str(e)}")
            
            # 3단계: 고평점 책으로 부족한 슬롯 채우기
            if len(recommended_book_ids) < count:
                try:
                    remaining_slots = count - len(recommended_book_ids)
                    
                    # 고평점 책 필터 추천
                    high_rated_recommendations = recombee_client.send(
                        RecommendItemsToUser(
                            str(user_id),
                            remaining_slots,
                            return_properties=True,
                            included_properties=['title', 'author', 'description', 'category', 'publisher', 'rating'],
                            filter="'rating' >= 4.0",  # 평점 4.0 이상
                            diversity=0.5,  # 높은 다양성
                            excluded_items=[str(book_id) for book_id in recommended_book_ids]
                        )
                    )
                    
                    high_rated_ids = [int(rec['id']) for rec in high_rated_recommendations['recomms']]
                    recommended_book_ids.extend(high_rated_ids)
                    
                    logger.info(f"고평점 책 추천: {len(high_rated_ids)}개")
                    
                except Exception as e:
                    logger.warning(f"고평점 책 추천 실패: {str(e)}")
            
            # 4단계: 여전히 부족하면 일반 추천으로 채우기
            if len(recommended_book_ids) < count:
                try:
                    remaining_slots = count - len(recommended_book_ids)
                    
                    general_recommendations = recombee_client.send(
                        RecommendItemsToUser(
                            str(user_id),
                            remaining_slots,
                            return_properties=True,
                            included_properties=['title', 'author', 'description', 'category', 'publisher'],
                            diversity=0.6,  # 매우 높은 다양성
                            excluded_items=[str(book_id) for book_id in recommended_book_ids]
                        )
                    )
                    
                    general_ids = [int(rec['id']) for rec in general_recommendations['recomms']]
                    recommended_book_ids.extend(general_ids)
                    
                    logger.info(f"일반 추천: {len(general_ids)}개")
                    
                except Exception as e:
                    logger.warning(f"일반 추천 실패: {str(e)}")
                    # 최후의 수단으로 DB에서 직접 추천
                    remaining_slots = count - len(recommended_book_ids)
                    popular_books = Book.objects.exclude(
                        id__in=recommended_book_ids
                    ).order_by('-customer_review_rank')[:remaining_slots]
                    
                    recommended_book_ids.extend([book.id for book in popular_books])
            
        else:
            # 비로그인 사용자에게는 다양한 콘텐츠 기반 추천
            try:
                # 카테고리별 균형잡힌 추천
                categories = Category.objects.all()[:5]  # 상위 5개 카테고리
                recommended_book_ids = []
                
                books_per_category = max(1, count // len(categories))
                
                for category in categories:
                    # 카테고리별로 고평점 책 추천
                    category_books = Book.objects.filter(
                        category=category
                    ).exclude(
                        id__in=recommended_book_ids
                    ).order_by('-customer_review_rank')[:books_per_category]
                    
                    recommended_book_ids.extend([book.id for book in category_books])
                
                # 부족한 부분은 전체 고평점 도서로 채우기
                if len(recommended_book_ids) < count:
                    remaining_slots = count - len(recommended_book_ids)
                    popular_books = Book.objects.exclude(
                        id__in=recommended_book_ids
                    ).order_by('-customer_review_rank')[:remaining_slots]
                    
                    recommended_book_ids.extend([book.id for book in popular_books])
                
                logger.info(f"비로그인 사용자 콘텐츠 기반 추천: {len(recommended_book_ids)}개")
                
            except Exception as e:
                logger.warning(f"비로그인 사용자 추천 실패: {str(e)}")
                # 최후의 수단으로 최신 책들 추천
                latest_books = Book.objects.order_by('-customer_review_rank')[:count]
                recommended_book_ids = [book.id for book in latest_books]
        
        # 추천된 책들의 상세 정보 가져오기
        recommended_books = Book.objects.filter(
            id__in=recommended_book_ids
        ).select_related('author', 'category')
        
        # 추천 순서 유지
        book_dict = {book.id: book for book in recommended_books}
        ordered_books = [book_dict[book_id] for book_id in recommended_book_ids if book_id in book_dict]
        
        serializer = BookSerializer(ordered_books, many=True)
        
        return Response({
            'recommendations': serializer.data,
            'count': len(serializer.data),
            'user_authenticated': user_id is not None,
            'recommendation_type': 'hybrid' if user_id else 'content_based',
            'algorithm_info': {
                'collaborative_filtering': user_id is not None,
                'content_based_filtering': True,
                'diversity_optimization': True,
                'preference_analysis': user_id is not None
            }
        })
        
    except Exception as e:
        logger.error(f"하이브리드 추천 시스템 오류: {str(e)}")
        # 오류 발생 시 기본 추천 (고평점 책들)
        try:
            fallback_books = Book.objects.select_related('author', 'category').order_by('-customer_review_rank')[:count]
            serializer = BookSerializer(fallback_books, many=True)
            
            return Response({
                'recommendations': serializer.data,
                'count': len(serializer.data),
                'user_authenticated': False,
                'fallback': True,
                'error': f'추천 시스템 오류로 고평점 책을 제공합니다: {str(e)}'
            })
        except Exception as fallback_error:
            return Response({
                'error': f'추천을 가져올 수 없습니다: {str(fallback_error)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)