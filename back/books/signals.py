from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import TagRating
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

# Recombee 클라이언트 초기화
RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
recombee_client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

def sync_tag_rating_to_recombee_sync(user_id, book_id, rating_value=1.0, timestamp=None, update_book_tags=True):
    """
    동기 방식으로 태그 평가를 Recombee에 전송
    """
    try:
        # 사용자 추가 (이미 존재하면 무시)
        try:
            recombee_client.send(AddUser(str(user_id)))
        except:
            pass
        
        # 평가 추가
        recombee_client.send(AddRating(
            str(user_id), 
            str(book_id), 
            rating=rating_value,
            timestamp=timestamp
        ))
        
        # 책의 태그 정보 업데이트 (중복 호출 방지를 위한 옵션)
        if update_book_tags:
            update_book_tags_sync(book_id)
        
        logger.info(f"태그 평가 동기화 완료: 사용자 {user_id}, 책 {book_id}")
        return True
        
    except Exception as e:
        logger.error(f"태그 평가 동기화 실패: {e}")
        # 에러 발생해도 Django 뷰는 정상 진행하도록 False 반환
        return False

def delete_tag_rating_from_recombee_sync(user_id, book_id, timestamp=None, update_book_tags=True):
    """
    동기 방식으로 태그 평가를 Recombee에서 삭제
    """
    try:
        recombee_client.send(DeleteRating(
            str(user_id), 
            str(book_id),
            timestamp=timestamp
        ))
        
        # 책의 태그 정보 업데이트 (중복 호출 방지를 위한 옵션)
        if update_book_tags:
            update_book_tags_sync(book_id)
        
        logger.info(f"태그 평가 삭제 완료: 사용자 {user_id}, 책 {book_id}")
        return True
        
    except Exception as e:
        logger.error(f"태그 평가 삭제 실패: {e}")
        # 에러 발생해도 Django 뷰는 정상 진행하도록 False 반환
        return False

def update_book_tags_sync(book_id):
    """
    동기 방식으로 책의 태그 정보를 Recombee에 업데이트
    """
    try:
        from .models import Book, TagRating
        
        # 책 정보 가져오기
        book = Book.objects.select_related('author', 'category').get(id=book_id)
        
        # 태그 정보 수집
        tag_ratings = TagRating.objects.filter(book=book).select_related('tag')
        tags = list(set([rating.tag.name for rating in tag_ratings]))
        
        # 아이템 속성 업데이트
        recombee_client.send(SetItemValues(
            str(book_id),
            {
                'title': book.title,
                'author': book.author.name,
                'description': book.description[:500],
                'category': book.category.name,
                'publisher': book.publisher,
                'tags': tags,
                'rating': float(book.customer_review_rank) if book.customer_review_rank else 0.0
            }
        ))
        
        logger.info(f"책 태그 정보 업데이트 완료: 책 {book_id}, 태그 수: {len(tags)}")
        return True
        
    except Exception as e:
        logger.error(f"책 태그 정보 업데이트 실패: {e}")
        return False

@receiver(post_save, sender=TagRating)
def sync_tag_rating_to_recombee(sender, instance, created, **kwargs):
    """
    TagRating이 생성/수정될 때 Recombee에 동기화
    """
    if created:
        # 설정에 따라 동기/비동기 선택
        if getattr(settings, 'RECOMBEE_USE_ASYNC', False):
            # 비동기 처리 (Celery 필요)
            try:
                from .tasks import sync_tag_rating_to_recombee_async, update_book_tags_async
                sync_tag_rating_to_recombee_async.delay(
                    user_id=instance.user.id,
                    book_id=instance.book.id,
                    rating_value=1.0,
                    timestamp=instance.created_at.timestamp()
                )
                update_book_tags_async.delay(instance.book.id)
                logger.info(f"비동기 태그 평가 동기화 예약: 사용자 {instance.user.id}, 책 {instance.book.id}")
            except ImportError:
                logger.warning("Celery 태스크를 찾을 수 없어 동기 방식으로 처리합니다.")
                sync_tag_rating_to_recombee_sync(
                    user_id=instance.user.id,
                    book_id=instance.book.id,
                    rating_value=1.0,
                    timestamp=instance.created_at.timestamp()
                )
        else:
            # 동기 방식으로 처리 (빠른 응답)
            sync_tag_rating_to_recombee_sync(
                user_id=instance.user.id,
                book_id=instance.book.id,
                rating_value=1.0,
                timestamp=instance.created_at.timestamp()
            )

@receiver(post_delete, sender=TagRating)
def delete_tag_rating_from_recombee(sender, instance, **kwargs):
    """
    TagRating이 삭제될 때 Recombee에서도 삭제
    """
    # 설정에 따라 동기/비동기 선택
    if getattr(settings, 'RECOMBEE_USE_ASYNC', False):
        # 비동기 처리 (Celery 필요)
        try:
            from .tasks import delete_tag_rating_from_recombee_async, update_book_tags_async
            delete_tag_rating_from_recombee_async.delay(
                user_id=instance.user.id,
                book_id=instance.book.id,
                timestamp=instance.created_at.timestamp()
            )
            update_book_tags_async.delay(instance.book.id)
            logger.info(f"비동기 태그 평가 삭제 예약: 사용자 {instance.user.id}, 책 {instance.book.id}")
        except ImportError:
            logger.warning("Celery 태스크를 찾을 수 없어 동기 방식으로 처리합니다.")
            delete_tag_rating_from_recombee_sync(
                user_id=instance.user.id,
                book_id=instance.book.id,
                timestamp=instance.created_at.timestamp()
            )
    else:
        # 동기 방식으로 처리
        delete_tag_rating_from_recombee_sync(
            user_id=instance.user.id,
            book_id=instance.book.id,
            timestamp=instance.created_at.timestamp()
        ) 