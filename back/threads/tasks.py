from celery import shared_task
from django.conf import settings
from django.contrib.auth import get_user_model
from .models import Thread, Comment
import openai
import time
import logging

logger = logging.getLogger(__name__)
User = get_user_model()

@shared_task
def generate_gpt_comment(thread_id):
    """
    쓰레드 생성 후 10초 대기 후 GPT 댓글을 생성하는 태스크
    """
    try:
        # 10초 대기
        # time.sleep(10)
        
        # 쓰레드 조회
        thread = Thread.objects.select_related('user', 'book').get(id=thread_id)
        
        # OpenAI API 키 확인
        if not settings.OPENAI_API_KEY:
            logger.error("OpenAI API 키가 설정되지 않았습니다.")
            return {"error": "OpenAI API 키가 설정되지 않았습니다."}
        
        # OpenAI 클라이언트 설정
        client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        
        # GPT에게 전달할 프롬프트 생성
        prompt = f"""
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
        
        # GPT API 호출
        response = client.responses.create(
            model="gpt-4o-mini",
            input=[
                {
                    "role": "system",
                    "content": [
                        {
                            "type": "input_text",
                            "text": "당신은 독서를 좋아하고 깊이 있는 토론을 즐기는 독서가입니다. 항상 정중하고 건설적인 댓글을 작성합니다."
                        }
                    ]
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": prompt
                        }
                    ]
                },
            ],
            text={"format": {"type": "json_object"}},
            max_tokens=300,
            temperature=0.7
        )
        
        gpt_comment_content = response.choices[0].message.content.strip()
        
        # GPT 사용자 계정 찾기 또는 생성
        gpt_user, created = User.objects.get_or_create(
            nickname='gpt_assistant',
            defaults={
                'nickname': 'GPT 독서 도우미',
                'email': 'gpt@bookbok.com',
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
        
        return {
            "success": True,
            "thread_id": thread_id,
            "comment_id": comment.id,
            "comment_content": gpt_comment_content
        }
        
    except Thread.DoesNotExist:
        logger.error(f"쓰레드를 찾을 수 없습니다. Thread ID: {thread_id}")
        return {"error": f"쓰레드를 찾을 수 없습니다. Thread ID: {thread_id}"}
    
    except Exception as e:
        logger.error(f"GPT 댓글 생성 중 오류 발생: {str(e)}")
        return {"error": f"GPT 댓글 생성 중 오류 발생: {str(e)}"} 