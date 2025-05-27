from django.core.management.base import BaseCommand
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from books.models import Book
from django.contrib.auth import get_user_model
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Recombee 추천 모델 학습을 트리거합니다'

    def handle(self, *args, **options):
        # Recombee 클라이언트 초기화
        RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
        RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
        client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

        try:
            User = get_user_model()
            users = User.objects.all()
            books = Book.objects.all()

            self.stdout.write('Recombee 추천 모델 학습을 시작합니다...')
            
            # 1. 사용자 기반 추천 모델 학습 트리거
            if users.exists():
                first_user = users.first()
                try:
                    result = client.send(RecommendItemsToUser(str(first_user.id), 5))
                    self.stdout.write('✓ 사용자 기반 모델 학습 트리거 성공')
                    self.stdout.write(f'  추천 결과: {len(result["recomms"])}개 아이템')
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'✗ 사용자 기반 학습 실패: {e}'))
            
            # 2. 콘텐츠 기반 추천 모델 학습 트리거
            if books.exists() and users.exists():
                first_book = books.first()
                first_user = users.first()
                try:
                    result = client.send(RecommendItemsToItem(str(first_book.id), str(first_user.id), count=5, return_properties=True))
                    self.stdout.write('✓ 아이템 기반 모델 학습 트리거 성공')
                    self.stdout.write(f'  추천 결과: {len(result["recomms"])}개 아이템')
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'✗ 아이템 기반 학습 실패: {e}'))
            
            # 3. 다양한 사용자들에 대해 추천 요청 (모델 학습 강화)
            self.stdout.write('\n다양한 사용자들에 대해 추천을 요청합니다...')
            success_count = 0
            for user in users[:5]:  # 처음 5명의 사용자
                try:
                    result = client.send(RecommendItemsToUser(str(user.id), 3))
                    success_count += 1
                except Exception as e:
                    self.stdout.write(f'  사용자 {user.id} 추천 실패: {e}')
            
            self.stdout.write(f'  {success_count}/{min(5, users.count())}명의 사용자 추천 성공')
            
            # 4. 다양한 아이템들에 대해 유사 아이템 추천 (콘텐츠 기반 학습 강화)
            self.stdout.write('\n다양한 아이템들에 대해 유사 아이템 추천을 요청합니다...')
            success_count = 0
            if users.exists():
                target_user = users.first()
                for book in books[:5]:  # 처음 5개의 책
                    try:
                        result = client.send(RecommendItemsToItem(str(book.id), str(target_user.id), count=3, return_properties=True))
                        success_count += 1
                    except Exception as e:
                        self.stdout.write(f'  책 {book.id} 유사 아이템 추천 실패: {e}')
                
                self.stdout.write(f'  {success_count}/{min(5, books.count())}개의 아이템 유사 추천 성공')
            else:
                self.stdout.write('  사용자가 없어 아이템 기반 추천을 건너뜁니다.')

            self.stdout.write(self.style.SUCCESS('\n✅ 추천 모델 학습이 완료되었습니다!'))
            self.stdout.write('🎯 이제 개인화된 추천이 가능해졌습니다.')
            self.stdout.write('📈 더 많은 사용자 상호작용이 있을수록 추천 품질이 향상됩니다.')

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'모델 학습 중 오류가 발생했습니다: {e}'))
            logger.error(f'Recombee 모델 학습 오류: {e}') 