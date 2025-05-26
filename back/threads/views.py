# threads/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Thread, Comment
from .serializers import ThreadSerializer, ThreadCreateSerializer, CommentSerializer, CommentCreateSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_thread(request):
    serializer = ThreadCreateSerializer(data=request.data)
    if serializer.is_valid():
        thread = serializer.save(user=request.user)
        # 생성된 쓰레드의 전체 정보를 반환
        created_thread = Thread.objects.select_related('user', 'book', 'book__author').get(id=thread.id)
        response_serializer = ThreadSerializer(created_thread)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def thread_detail(request, thread_id):
    try:
        thread = Thread.objects.select_related('user', 'book', 'book__author').prefetch_related('comments__user', 'comments__replies__user').get(id=thread_id)
        serializer = ThreadSerializer(thread)
        return Response(serializer.data)
    except Thread.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_thread(request, thread_id):
    try:
        thread = Thread.objects.get(id=thread_id)
        if thread.user != request.user:
            return Response({'detail': '권한이 없습니다.'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = ThreadCreateSerializer(thread, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            # 업데이트된 쓰레드를 전체 정보와 함께 반환
            updated_thread = Thread.objects.select_related('user', 'book', 'book__author').get(id=thread_id)
            response_serializer = ThreadSerializer(updated_thread)
            return Response(response_serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Thread.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_thread(request, thread_id):
    try:
        thread = Thread.objects.get(id=thread_id)
        if thread.user != request.user:
            return Response({'detail': '권한이 없습니다.'}, status=status.HTTP_403_FORBIDDEN)
        thread.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except Thread.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def thread_list(request):
    threads = Thread.objects.select_related('user', 'book', 'book__author').all().order_by('-created_at')
    serializer = ThreadSerializer(threads, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_threads(request, book_id):
    """특정 책에 대한 쓰레드 목록"""
    threads = Thread.objects.filter(book_id=book_id).select_related('user', 'book', 'book__author').order_by('-created_at')
    serializer = ThreadSerializer(threads, many=True)
    return Response(serializer.data)

# 댓글 관련 뷰들
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_comment(request, thread_id):
    try:
        thread = Thread.objects.get(id=thread_id)
        serializer = CommentCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user, thread=thread)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Thread.DoesNotExist:
        return Response({'detail': '쓰레드를 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_comment(request, comment_id):
    try:
        comment = Comment.objects.get(id=comment_id)
        if comment.user != request.user:
            return Response({'detail': '권한이 없습니다.'}, status=status.HTTP_403_FORBIDDEN)
        if comment.is_deleted:
            return Response({'detail': '삭제된 댓글은 수정할 수 없습니다.'}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = CommentCreateSerializer(comment, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            response_serializer = CommentSerializer(comment)
            return Response(response_serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Comment.DoesNotExist:
        return Response({'detail': '댓글을 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_comment(request, comment_id):
    try:
        comment = Comment.objects.get(id=comment_id)
        if comment.user != request.user:
            return Response({'detail': '권한이 없습니다.'}, status=status.HTTP_403_FORBIDDEN)
        
        # 실제 삭제가 아닌 삭제 표시
        comment.delete_comment()
        response_serializer = CommentSerializer(comment)
        return Response(response_serializer.data)
    except Comment.DoesNotExist:
        return Response({'detail': '댓글을 찾을 수 없습니다.'}, status=status.HTTP_404_NOT_FOUND)