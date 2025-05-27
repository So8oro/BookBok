from django.shortcuts import render
from django.db.models import Count, Q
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
    """도서에 태그 평가하기"""
    try:
        book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return Response({'error': '도서를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = TagRatingCreateSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    tag_ids = serializer.validated_data['tag_ids']
    
    # 기존 평가 삭제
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
    
    # 생성된 평가 반환
    response_serializer = TagRatingSerializer(created_ratings, many=True)
    return Response({
        'message': f'{len(created_ratings)}개의 태그 평가가 저장되었습니다.',
        'ratings': response_serializer.data
    }, status=status.HTTP_201_CREATED)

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
