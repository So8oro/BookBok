from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from .models import TagRating, Book
import logging

logger = logging.getLogger(__name__)

# Recombee 클라이언트 초기화
RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
recombee_client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

@receiver(post_save, sender=TagRating)
def update_recombee_on_tag_rating_created(sender, instance, created, **kwargs):
    """
    TagRating이 생성될 때 Recombee에 실시간 업데이트
    """
    if created:  # 새로 생성된 경우만
        try:
            user_id = str(instance.user.id)
            item_id = str(instance.book.id)
            
            # 1. 사용자 상호작용 추가
            recombee_client.send(AddRating(
                user_id,
                item_id,
                rating=1.0,  # 태그 선택 = 긍정적 평가
                timestamp=instance.created_at.timestamp()
            ))
            
            # 2. 책의 태그 정보 업데이트
            update_book_tags_in_recombee(instance.book)
            
            logger.info(f"Recombee 실시간 업데이트 성공: 사용자 {user_id}, 책 {item_id}")
            
        except Exception as e:
            logger.error(f"Recombee 실시간 업데이트 실패: {e}")

@receiver(post_delete, sender=TagRating)
def update_recombee_on_tag_rating_deleted(sender, instance, **kwargs):
    """
    TagRating이 삭제될 때 Recombee에 실시간 업데이트
    """
    try:
        # 책의 태그 정보 업데이트 (삭제된 태그 반영)
        update_book_tags_in_recombee(instance.book)
        
        logger.info(f"Recombee 태그 삭제 반영: 책 {instance.book.id}")
        
    except Exception as e:
        logger.error(f"Recombee 태그 삭제 반영 실패: {e}")

def update_book_tags_in_recombee(book):
    """
    특정 책의 태그 정보를 Recombee에 업데이트
    """
    try:
        # 해당 책의 모든 태그 다시 수집
        tag_ratings = TagRating.objects.filter(book=book).select_related('tag')
        tags = list(set([rating.tag.name for rating in tag_ratings]))
        
        item_id = str(book.id)
        
        # 책의 태그 속성만 업데이트
        recombee_client.send(SetItemValues(
            item_id,
            {'tags': tags}
        ))
        
        logger.info(f"책 {book.title}의 태그 업데이트 완료: {tags}")
        
    except Exception as e:
        logger.error(f"책 태그 업데이트 실패: {e}") 