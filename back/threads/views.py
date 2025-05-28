# threads/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Thread, Comment
from .serializers import ThreadSerializer, ThreadCreateSerializer, CommentSerializer, CommentCreateSerializer
import logging
import threading
import time
import os

logger = logging.getLogger(__name__)

def create_gpt_comment_sync(thread_id):
    """
    동기적으로 GPT 댓글을 생성하는 함수 (10초 대기 후 실행)
    """
    def delayed_comment_creation():

        time.sleep(10)  # 10초 대기

        try:
            from django.conf import settings
            from django.contrib.auth import get_user_model
            
            User = get_user_model()
            
            # 쓰레드 조회
            thread = Thread.objects.select_related('user', 'book').get(id=thread_id)
            
            # OpenAI API 키 확인
            if not settings.OPENAI_API_KEY:
                logger.error("OpenAI API 키가 설정되지 않았습니다.")
                return
            
            # GPT에게 전달할 프롬프트 생성
            prompt = (
                f"""
                다음은 독서 토론 쓰레드입니다. 이 쓰레드에 대해 건설적이고 통찰력 있는 댓글을 작성해주세요.

                책 제목: {thread.book.title}
                저자: {thread.book.author.name if thread.book.author else '알 수 없음'}
                쓰레드 제목: {thread.title}
                쓰레드 내용: {thread.content}

                다음 조건을 만족하는 댓글을 작성해주세요:
                1. 한국어로 작성
                2. 200자 이내로 간결하게
                3. 책의 내용이나 주제와 연관된 통찰 제공
                4. 토론을 유도할 수 있는 질문이나 관점 포함
                5. 정중하고 건설적인 톤 유지

                댓글:
                """
            )
            
            # GPT API 호출
            try:
                import openai
                
                # 가장 기본적인 방식으로 API 키 설정
                openai.api_key = settings.OPENAI_API_KEY

                 # OpenAI 클라이언트 설정
                client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
                
                # 호출
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "당신은 독서를 좋아하고 깊이 있는 토론을 즐기는 독서가입니다. 항상 정중하고 건설적인 댓글을 작성합니다."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=300,
                    temperature=0.7
                )
                gpt_comment_content = response.choices[0].message.content.strip()
            except Exception as api_error:
                logger.error(f"OpenAI API 호출 오류: {str(api_error)}")
                # 대체 방법으로 간단한 댓글 생성
                gpt_comment_content = f"'{thread.title}'에 대한 흥미로운 관점이네요! 이 주제에 대해 더 깊이 생각해볼 수 있는 좋은 기회인 것 같습니다. 다른 분들의 의견도 궁금하네요."
            
            # GPT 사용자 계정 찾기 또는 생성
            gpt_user, created = User.objects.get_or_create(
                email='gpt@bookbok.com',
                defaults={
                    'nickname': 'GPT 독서 도우미',
                    'is_active': True
                }
            )
            
            # GPT 댓글 생성
            comment = Comment.objects.create(
                thread=thread,
                user=gpt_user,
                content=gpt_comment_content
            )
            
            logger.info(f"GPT 댓글이 성공적으로 생성되었습니다. Thread ID: {thread_id}, Comment ID: {comment.id}")
            
        except Exception as e:
            logger.error(f"GPT 댓글 생성 중 오류 발생: {str(e)}")
    
    # 백그라운드 스레드에서 실행
    thread = threading.Thread(target=delayed_comment_creation)
    thread.daemon = True
    thread.start()

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_thread(request):
    serializer = ThreadCreateSerializer(data=request.data)
    if serializer.is_valid():
        thread = serializer.save(user=request.user)
        
        # GPT 댓글 생성을 백그라운드에서 실행 (10초 후)
        create_gpt_comment_sync(thread.id)
        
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