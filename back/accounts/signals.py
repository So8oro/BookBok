from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
import logging

logger = logging.getLogger(__name__)

# Recombee 클라이언트 초기화
RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
recombee_client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

User = get_user_model()

@receiver(post_save, sender=User)
def add_user_to_recombee(sender, instance, created, **kwargs):
    """
    새로운 사용자가 생성될 때 자동으로 Recombee에 등록
    """
    if created:  # 새로 생성된 사용자만
        try:
            user_id = str(instance.id)
            
            # Recombee에 사용자 추가
            recombee_client.send(AddUser(user_id))
            
            logger.info(f"신규 사용자 Recombee 등록 성공: {instance.email} (ID: {user_id})")
            
        except Exception as e:
            # 이미 존재하는 사용자는 무시하고, 다른 오류만 로그
            if 'already exists' not in str(e).lower():
                logger.error(f"신규 사용자 Recombee 등록 실패: {instance.email}, 오류: {e}")
            else:
                logger.info(f"사용자가 이미 Recombee에 존재함: {instance.email}") 