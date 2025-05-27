from django.core.management.base import BaseCommand
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from django.contrib.auth import get_user_model
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Recombee에 신규 사용자들을 동기화합니다'

    def add_arguments(self, parser):
        parser.add_argument(
            '--all',
            action='store_true',
            help='모든 사용자를 동기화합니다 (기본값: 신규 사용자만)',
        )

    def handle(self, *args, **options):
        # Recombee 클라이언트 초기화
        RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
        RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
        client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

        try:
            User = get_user_model()
            
            if options['all']:
                users = User.objects.all()
                self.stdout.write('모든 사용자를 Recombee에 동기화합니다...')
            else:
                # 최근 7일 내 가입한 사용자들 (신규 사용자로 간주)
                from datetime import datetime, timedelta
                week_ago = datetime.now() - timedelta(days=7)
                users = User.objects.filter(date_joined__gte=week_ago)
                self.stdout.write('최근 7일 내 신규 가입한 사용자들을 Recombee에 동기화합니다...')

            success_count = 0
            already_exists_count = 0
            error_count = 0

            for user in users:
                try:
                    user_id = str(user.id)
                    client.send(AddUser(user_id))
                    
                    self.stdout.write(f'  ✓ 사용자 {user.email} (ID: {user_id}) 추가됨')
                    success_count += 1
                    
                except Exception as e:
                    if 'already exists' in str(e).lower():
                        self.stdout.write(f'  - 사용자 {user.email} (ID: {user.id})가 이미 존재함')
                        already_exists_count += 1
                    else:
                        self.stdout.write(self.style.WARNING(f'  ✗ 사용자 {user.email} 추가 실패: {e}'))
                        error_count += 1

            # 결과 요약
            total_users = users.count()
            self.stdout.write(self.style.SUCCESS(f'\n✅ 사용자 동기화 완료!'))
            self.stdout.write(f'📊 동기화 결과:')
            self.stdout.write(f'   - 총 대상 사용자: {total_users}명')
            self.stdout.write(f'   - 새로 추가됨: {success_count}명')
            self.stdout.write(f'   - 이미 존재함: {already_exists_count}명')
            if error_count > 0:
                self.stdout.write(f'   - 오류 발생: {error_count}명')

            # 추가 안내
            if success_count > 0:
                self.stdout.write(f'\n🎯 {success_count}명의 신규 사용자가 Recombee에 추가되었습니다.')
                self.stdout.write('이제 이들에게도 개인화된 추천이 제공됩니다!')

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'사용자 동기화 중 오류가 발생했습니다: {e}'))
            logger.error(f'Recombee 사용자 동기화 오류: {e}') 