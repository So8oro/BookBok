from celery import shared_task
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from django.utils import timezone
from datetime import timedelta
import logging

logger = logging.getLogger(__name__)

# Recombee 클라이언트 설정
RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
recombee_client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

@shared_task(bind=True, max_retries=3)
def update_book_tags_async(self, book_id):
    """
    책의 태그 정보를 Recombee에 비동기적으로 업데이트
    """
    try:
        from books.models import Book, TagRating
        
        # 책 정보 가져오기
        book = Book.objects.select_related('author', 'category').get(id=book_id)
        
        # 책의 태그 정보 수집
        tag_ratings = TagRating.objects.filter(book=book).select_related('tag')
        tags = list(set([rating.tag.name for rating in tag_ratings]))
        
        # Recombee에 책 속성 업데이트
        recombee_client.send(SetItemValues(
            str(book.id),
            {
                'title': book.title,
                'author': book.author.name,
                'description': book.description[:500] if book.description else '',
                'category': book.category.name,
                'publisher': book.publisher,
                'tags': tags,
                'rating': float(book.customer_review_rank) if book.customer_review_rank else 0.0
            }
        ))
        
        logger.info(f"책 {book.title}의 태그 정보가 Recombee에 업데이트되었습니다: {tags}")
        return f"Success: 책 {book.title}의 태그 업데이트 완료"
        
    except Exception as exc:
        logger.error(f"Recombee 태그 업데이트 실패 (책 ID: {book_id}): {exc}")
        
        # 재시도 설정
        if self.request.retries < self.max_retries:
            logger.info(f"재시도 중... ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(exc=exc, countdown=60 * (2 ** self.request.retries))
        
        return f"Failed: 책 ID {book_id} 태그 업데이트 실패"

@shared_task(bind=True, max_retries=3)
def sync_tag_rating_to_recombee_async(self, user_id, book_id, rating_value, timestamp):
    """
    태그 평가를 Recombee에 비동기적으로 동기화
    """
    try:
        # Recombee에 평가 추가
        recombee_client.send(AddRating(
            str(user_id), 
            str(book_id), 
            rating=float(rating_value),
            timestamp=timestamp
        ))
        
        logger.info(f"사용자 {user_id}의 책 {book_id} 평가가 Recombee에 동기화되었습니다")
        return f"Success: 사용자 {user_id}의 평가 동기화 완료"
        
    except Exception as exc:
        logger.error(f"Recombee 평가 동기화 실패: {exc}")
        
        # 재시도 설정
        if self.request.retries < self.max_retries:
            logger.info(f"재시도 중... ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(exc=exc, countdown=60 * (2 ** self.request.retries))
        
        return f"Failed: 평가 동기화 실패"

@shared_task(bind=True, max_retries=3)
def delete_tag_rating_from_recombee_async(self, user_id, book_id, timestamp):
    """
    태그 평가 삭제를 Recombee에 비동기적으로 동기화
    """
    try:
        # Recombee에서 평가 삭제
        recombee_client.send(DeleteRating(
            str(user_id), 
            str(book_id),
            timestamp=timestamp
        ))
        
        logger.info(f"사용자 {user_id}의 책 {book_id} 평가가 Recombee에서 삭제되었습니다")
        return f"Success: 사용자 {user_id}의 평가 삭제 완료"
        
    except Exception as exc:
        logger.error(f"Recombee 평가 삭제 실패: {exc}")
        
        # 재시도 설정
        if self.request.retries < self.max_retries:
            logger.info(f"재시도 중... ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(exc=exc, countdown=60 * (2 ** self.request.retries))
        
        return f"Failed: 평가 삭제 실패"

@shared_task
def periodic_recombee_sync():
    """
    주기적으로 Recombee 데이터 동기화 (선택사항)
    """
    try:
        from books.models import Book, TagRating
        
        # 최근 업데이트된 책들의 태그 정보 동기화
        recent_books = Book.objects.filter(
            tagrating__created_at__gte=timezone.now() - timedelta(hours=1)
        ).distinct()
        
        for book in recent_books:
            update_book_tags_async.delay(book.id)
        
        logger.info(f"주기적 동기화: {recent_books.count()}개 책의 태그 정보 업데이트 예약")
        return f"주기적 동기화 완료: {recent_books.count()}개 책"
        
    except Exception as exc:
        logger.error(f"주기적 동기화 실패: {exc}")
        return f"주기적 동기화 실패: {exc}" 