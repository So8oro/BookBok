from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Q
from .models import Author, AuthorLike
from .serializers import AuthorSerializer, AuthorDetailSerializer, AuthorLikeSerializer

# Create your views here.

class AuthorListView(generics.ListAPIView):
    """작가 목록 조회 (검색 기능 포함)"""
    serializer_class = AuthorSerializer
    
    def get_queryset(self):
        queryset = Author.objects.all()
        search_query = self.request.query_params.get('search_query', None)
        
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(info__icontains=search_query)
            )
        
        return queryset

class AuthorDetailView(generics.RetrieveAPIView):
    """작가 상세 정보 조회"""
    queryset = Author.objects.all()
    serializer_class = AuthorDetailSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def author_like(request, author_id):
    """작가 좋아요/좋아요 취소"""
    try:
        author = Author.objects.get(id=author_id)
    except Author.DoesNotExist:
        return Response({'error': '작가를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    author_like, created = AuthorLike.objects.get_or_create(
        user=request.user,
        author=author
    )
    
    if not created:
        # 이미 좋아요가 있으면 삭제 (좋아요 취소)
        author_like.delete()
        return Response({'message': '좋아요를 취소했습니다.', 'liked': False}, status=status.HTTP_200_OK)
    else:
        # 새로운 좋아요 생성
        return Response({'message': '좋아요를 추가했습니다.', 'liked': True}, status=status.HTTP_201_CREATED)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def author_like_status(request, author_id):
    """작가 좋아요 상태 확인"""
    try:
        author = Author.objects.get(id=author_id)
    except Author.DoesNotExist:
        return Response({'error': '작가를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)
    
    is_liked = AuthorLike.objects.filter(user=request.user, author=author).exists()
    like_count = AuthorLike.objects.filter(author=author).count()
    
    return Response({
        'liked': is_liked,
        'like_count': like_count
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_liked_authors(request):
    """사용자가 좋아요한 작가 목록"""
    liked_authors = Author.objects.filter(authorlike__user=request.user)
    serializer = AuthorSerializer(liked_authors, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)