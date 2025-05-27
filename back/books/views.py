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
    사용자에게 책 추천
    """
    try:
        user_id = request.user.id if request.user.is_authenticated else None
        count = int(request.GET.get('count', 10))
        
        if user_id:
            # 로그인한 사용자에게 개인화된 추천
            try:
                recommendations = recombee_client.send(
                    RecommendItemsToUser(
                        str(user_id),
                        count,
                        return_properties=True,
                        included_properties=['title', 'author', 'description', 'category', 'publisher']
                    )
                )
                
                # 추천된 책 ID 목록
                recommended_book_ids = [int(rec['id']) for rec in recommendations['recomms']]
                
            except Exception as e:
                logger.warning(f"개인화 추천 실패, 인기 아이템으로 대체: {str(e)}")
                # 개인화 추천 실패 시 인기 아이템으로 대체
                try:
                    # 첫 번째 책을 기준으로 유사한 책들 추천
                    first_book = Book.objects.first()
                    if first_book:
                        recommendations = recombee_client.send(
                            RecommendItemsToItem(
                                str(first_book.id),  # 실제 존재하는 책 ID
                                str(user_id),  # target_user_id 필요
                                count=count,
                                return_properties=True,
                                included_properties=['title', 'author', 'description', 'category', 'publisher']
                            )
                        )
                        recommended_book_ids = [int(rec['id']) for rec in recommendations['recomms']]
                    else:
                        # 책이 없으면 빈 리스트
                        recommended_book_ids = []
                except Exception as fallback_error:
                    logger.warning(f"아이템 기반 추천도 실패: {str(fallback_error)}")
                    # 최후의 수단으로 인기 책들 사용
                    popular_books = Book.objects.annotate(
                        rating_count=Count('tagrating')
                    ).order_by('-rating_count')[:count]
                    recommended_book_ids = [book.id for book in popular_books]
        else:
            # 비로그인 사용자에게는 인기 아이템 추천
            try:
                # 최근 많이 평가받은 책들을 추천
                popular_books = Book.objects.annotate(
                    rating_count=Count('tagrating')
                ).order_by('-rating_count')[:count]
                
                recommended_book_ids = [book.id for book in popular_books]
                
            except Exception as e:
                logger.warning(f"인기 아이템 추천 실패: {str(e)}")
                # 최후의 수단으로 최신 책들 추천
                latest_books = Book.objects.order_by('-id')[:count]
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
            'user_authenticated': user_id is not None
        })
        
    except Exception as e:
        logger.error(f"추천 시스템 오류: {str(e)}")
        # 오류 발생 시 기본 추천 (최신 책들)
        try:
            fallback_books = Book.objects.select_related('author', 'category').order_by('-id')[:count]
            serializer = BookSerializer(fallback_books, many=True)
            
            return Response({
                'recommendations': serializer.data,
                'count': len(serializer.data),
                'user_authenticated': False,
                'fallback': True,
                'error': f'추천 시스템 오류로 기본 추천을 제공합니다: {str(e)}'
            })
        except Exception as fallback_error:
            return Response({
                'error': f'추천을 가져올 수 없습니다: {str(fallback_error)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)