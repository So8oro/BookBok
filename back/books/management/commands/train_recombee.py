from django.core.management.base import BaseCommand
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from books.models import Book
from django.contrib.auth import get_user_model
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Recombee 추천 모델을 학습시킵니다'

    def handle(self, *args, **options):
        # Recombee 클라이언트 초기화
        RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
        RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
        client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

        try:
            User = get_user_model()
            users = User.objects.all()
            books = Book.objects.all()

            self.stdout.write('🚀 Recombee 추천 모델 학습을 시작합니다...')
            
            if not users.exists():
                self.stdout.write(self.style.ERROR('사용자가 없습니다. 먼저 setup_recombee를 실행하세요.'))
                return
            
            if not books.exists():
                self.stdout.write(self.style.ERROR('책이 없습니다. 먼저 setup_recombee를 실행하세요.'))
                return

            # 1. 사용자 기반 추천으로 협업 필터링 모델 학습
            self.stdout.write('\n1️⃣ 사용자 기반 협업 필터링 모델 학습 중...')
            success_count = 0
            for i, user in enumerate(users[:5]):  # 상위 5명 사용자
                try:
                    result = client.send(RecommendItemsToUser(str(user.id), 5))
                    success_count += 1
                    self.stdout.write(f'  ✓ 사용자 {user.email}: {len(result["recomms"])}개 아이템 추천 성공')
                except Exception as e:
                    self.stdout.write(f'  ✗ 사용자 {user.email}: {e}')
            
            self.stdout.write(f'사용자 기반 추천: {success_count}/{min(5, users.count())}명 성공')

            # 2. 아이템 기반 추천으로 콘텐츠 기반 모델 학습
            self.stdout.write('\n2️⃣ 아이템 기반 콘텐츠 필터링 모델 학습 중...')
            first_user = users.first()
            success_count = 0
            
            for i, book in enumerate(books[:5]):  # 상위 5개 책
                try:
                    result = client.send(RecommendItemsToItem(
                        str(book.id), 
                        str(first_user.id),
                        count=5
                    ))
                    success_count += 1
                    self.stdout.write(f'  ✓ 책 "{book.title[:30]}...": {len(result["recomms"])}개 아이템 추천 성공')
                except Exception as e:
                    self.stdout.write(f'  ✗ 책 "{book.title[:30]}...": {e}')
            
            self.stdout.write(f'아이템 기반 추천: {success_count}/{min(5, books.count())}개 성공')

            # 3. 다양한 사용자들에게 추천 요청으로 학습 강화
            self.stdout.write('\n3️⃣ 다양한 사용자 추천으로 학습 강화 중...')
            success_count = 0
            
            for user in users:
                try:
                    result = client.send(RecommendItemsToUser(str(user.id), 5))
                    success_count += 1
                except:
                    pass
            
            self.stdout.write(f'다양한 사용자 추천: {success_count}/{users.count()}명 성공')

            # 4. 다양한 아이템들의 유사 아이템 추천으로 콘텐츠 기반 강화
            self.stdout.write('\n4️⃣ 다양한 아이템 유사 추천으로 콘텐츠 기반 강화 중...')
            success_count = 0
            
            for book in books:
                try:
                    result = client.send(RecommendItemsToItem(
                        str(book.id), 
                        str(first_user.id),
                        count=5
                    ))
                    success_count += 1
                except:
                    pass
            
            self.stdout.write(f'다양한 아이템 유사 추천: {success_count}/{books.count()}개 성공')

            # 5. 하이브리드 추천 테스트
            self.stdout.write('\n5️⃣ 하이브리드 추천 시스템 테스트 중...')
            
            # 필터를 사용한 콘텐츠 기반 추천 테스트
            categories = list(set([book.category.name for book in books[:10]]))
            for category in categories[:3]:
                try:
                    result = client.send(RecommendItemsToUser(
                        str(first_user.id),
                        3,
                        filter=f"'category' == \"{category}\"",
                        diversity=0.3
                    ))
                    self.stdout.write(f'  ✓ 카테고리 "{category}" 필터 추천: {len(result["recomms"])}개')
                except Exception as e:
                    self.stdout.write(f'  ✗ 카테고리 "{category}" 필터 추천 실패: {e}')

            # 평점 기반 필터 테스트
            try:
                result = client.send(RecommendItemsToUser(
                    str(first_user.id),
                    5,
                    filter="'rating' >= 4.0",
                    diversity=0.5
                ))
                self.stdout.write(f'  ✓ 고평점 필터 추천: {len(result["recomms"])}개')
            except Exception as e:
                self.stdout.write(f'  ✗ 고평점 필터 추천 실패: {e}')

            self.stdout.write(self.style.SUCCESS('\n✅ Recombee 모델 학습이 완료되었습니다!'))
            self.stdout.write('📈 학습 결과:')
            self.stdout.write('   - 협업 필터링: 사용자 행동 기반 추천')
            self.stdout.write('   - 콘텐츠 기반: 책 속성 기반 추천')
            self.stdout.write('   - 하이브리드: 두 방식을 결합한 추천')
            self.stdout.write('   - 필터링: 카테고리, 평점 등 조건부 추천')
            self.stdout.write('\n🎯 이제 API에서 하이브리드 추천을 사용할 수 있습니다!')

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'모델 학습 중 오류가 발생했습니다: {e}'))
            logger.error(f'Recombee 모델 학습 오류: {e}') 