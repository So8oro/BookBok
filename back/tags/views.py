from django.shortcuts import render
from django.db.models import Count, Q
from django.db import transaction
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from books.models import Book, Tag, TagRating
from .models import TagCategory
from .serializers import (
    TagCategorySerializer, TagRatingSerializer, 
    BookTagStatsSerializer, TagRatingCreateSerializer
)
import logging

logger = logging.getLogger(__name__)

class TagCategoryListView(generics.ListAPIView):
    """태그 카테고리 목록 조회"""
    queryset = TagCategory.objects.filter(tags__is_active=True).distinct()
    serializer_class = TagCategorySerializer

@api_view(['GET'])
def book_tag_stats(request, book_id):
    """특정 도서의 태그 통계"""
    try:
        book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return Response({'error': '도서를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    # 해당 도서의 태그 평가 통계
    tag_stats = TagRating.objects.filter(book=book).values(
        'tag__id', 'tag__name', 'tag__category__name', 'tag__category__emoji'
    ).annotate(count=Count('tag')).order_by('-count')
    
    # 총 평가 수
    total_ratings = TagRating.objects.filter(book=book).count()
    
    # 퍼센티지 계산
    stats_data = []
    for stat in tag_stats:
        percentage = (stat['count'] / total_ratings * 100) if total_ratings > 0 else 0
        stats_data.append({
            'tag_id': stat['tag__id'],
            'tag_name': stat['tag__name'],
            'category_name': stat['tag__category__name'],
            'category_emoji': stat['tag__category__emoji'],
            'count': stat['count'],
            'percentage': round(percentage, 1)
        })
    
    serializer = BookTagStatsSerializer(stats_data, many=True)
    return Response({
        'book_id': book_id,
        'total_ratings': total_ratings,
        'tag_stats': serializer.data
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_book_tags(request, book_id):
    """사용자가 특정 도서에 평가한 태그 목록"""
    try:
        book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return Response({'error': '도서를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    user_ratings = TagRating.objects.filter(user=request.user, book=book)
    serializer = TagRatingSerializer(user_ratings, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def rate_book_tags(request, book_id):
    """도서에 태그 평가하기 - 최적화된 버전"""
    try:
        book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return Response({'error': '도서를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = TagRatingCreateSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    tag_ids = serializer.validated_data['tag_ids']
    
    try:
        # 트랜잭션으로 DB 작업을 묶어서 처리
        with transaction.atomic():
            # Signal을 발생시키지 않고 DB 작업만 수행
            from django.db.models.signals import post_save, post_delete
            from books.signals import sync_tag_rating_to_recombee, delete_tag_rating_from_recombee
            
            # Signal 임시 비활성화
            post_save.disconnect(sync_tag_rating_to_recombee, sender=TagRating)
            post_delete.disconnect(delete_tag_rating_from_recombee, sender=TagRating)
            
            try:
                # 기존 평가 삭제
                old_ratings = list(TagRating.objects.filter(user=request.user, book=book))
                TagRating.objects.filter(user=request.user, book=book).delete()
                
                # 새로운 평가 생성
                created_ratings = []
                for tag_id in tag_ids:
                    try:
                        tag = Tag.objects.get(id=tag_id, is_active=True)
                        rating, created = TagRating.objects.get_or_create(
                            user=request.user,
                            book=book,
                            tag=tag
                        )
                        if created:
                            created_ratings.append(rating)
                    except Tag.DoesNotExist:
                        continue
                
                # Signal 다시 연결
                post_save.connect(sync_tag_rating_to_recombee, sender=TagRating)
                post_delete.connect(delete_tag_rating_from_recombee, sender=TagRating)
                
                # Recombee 업데이트를 최적화된 방식으로 처리
                try:
                    from books.signals import update_book_tags_sync
                    from recombee_api_client.api_client import RecombeeClient
                    from recombee_api_client.api_requests import DeleteRating, AddRating, AddUser
                    
                    # Recombee 클라이언트 초기화
                    RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
                    RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
                    recombee_client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)
                    
                    # 사용자 추가 (한 번만)
                    try:
                        recombee_client.send(AddUser(str(request.user.id)))
                    except:
                        pass  # 이미 존재하는 사용자
                    
                    # 효율적인 방법: 기존 평가 모두 삭제하고 새로 추가
                    # 1. 기존 모든 평가 삭제 (timestamp 없이 - 해당 사용자+책의 모든 평가 삭제)
                    if old_ratings:
                        try:
                            # 각 개별 평가를 삭제하는 대신, 전체 사용자-책 조합 삭제
                            for old_rating in old_ratings:
                                try:
                                    recombee_client.send(DeleteRating(
                                        str(old_rating.user.id), 
                                        str(old_rating.book.id),
                                        timestamp=old_rating.created_at.timestamp()
                                    ))
                                except:
                                    pass  # 이미 삭제되었거나 존재하지 않음
                            logger.debug(f"기존 평가 {len(old_ratings)}개 삭제 시도 완료")
                        except Exception as delete_error:
                            logger.debug(f"기존 평가 삭제 중 일부 실패: {delete_error}")
                    
                    # 2. 새로운 평가들 추가
                    success_count = 0
                    for rating in created_ratings:
                        try:
                            recombee_client.send(AddRating(
                                str(rating.user.id), 
                                str(rating.book.id), 
                                rating=1.0,
                                timestamp=rating.created_at.timestamp()
                            ))
                            success_count += 1
                        except Exception as add_error:
                            # 409 에러는 이미 존재하는 평가이므로 성공으로 간주
                            if "409" in str(add_error) or "already exists" in str(add_error):
                                success_count += 1
                                logger.debug(f"평가가 이미 존재함 (정상): 사용자 {rating.user.id}, 책 {rating.book.id}")
                            else:
                                logger.warning(f"새 평가 추가 실패: {add_error}")
                    
                    # 3. 책 태그 정보 업데이트
                    if old_ratings or created_ratings:
                        update_book_tags_sync(book.id)
                    
                    logger.info(f"태그 평가 업데이트 완료: 사용자 {request.user.id}, 책 {book.id}, 삭제 {len(old_ratings)}개, 추가 성공 {success_count}/{len(created_ratings)}개")
                
                except Exception as recombee_error:
                    # Recombee 오류가 발생해도 DB 작업은 유지
                    logger.error(f"Recombee 업데이트 실패 (계속 진행): {recombee_error}")
                
            finally:
                # Signal이 반드시 다시 연결되도록 보장
                post_save.connect(sync_tag_rating_to_recombee, sender=TagRating)
                post_delete.connect(delete_tag_rating_from_recombee, sender=TagRating)
        
        # 응답 반환
        response_serializer = TagRatingSerializer(created_ratings, many=True)
        return Response({
            'message': f'{len(created_ratings)}개의 태그 평가가 저장되었습니다.',
            'ratings': response_serializer.data
        }, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        logger.error(f"태그 평가 저장 실패: {e}")
        return Response({
            'error': '태그 평가 저장 중 오류가 발생했습니다.'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_book_tag_rating(request, book_id, tag_id):
    """특정 태그 평가 삭제"""
    try:
        book = Book.objects.get(id=book_id)
        tag = Tag.objects.get(id=tag_id)
    except (Book.DoesNotExist, Tag.DoesNotExist):
        return Response({'error': '도서 또는 태그를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    try:
        rating = TagRating.objects.get(user=request.user, book=book, tag=tag)
        rating.delete()
        return Response({'message': '태그 평가가 삭제되었습니다.'}, status=status.HTTP_204_NO_CONTENT)
    except TagRating.DoesNotExist:
        return Response({'error': '해당 태그 평가를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
