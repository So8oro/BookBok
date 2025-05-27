from django.core.management.base import BaseCommand
from recombee_api_client.api_client import RecombeeClient
from recombee_api_client.api_requests import *
from books.models import Book, TagRating
from django.contrib.auth import get_user_model
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Recombee 데이터베이스를 초기화하고 데이터를 동기화합니다'

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='데이터베이스를 초기화합니다 (기존 데이터 삭제)',
        )

    def handle(self, *args, **options):
        # Recombee 클라이언트 초기화
        RECOMBEE_DATABASE_ID = 'bookbok-bookbook'
        RECOMBEE_PRIVATE_TOKEN = 'OQURMNck162SLbIhEpwtqDqjjh7nHCz6EvidIrDmq8OpsiL8zZUZ7GMIipcEfOOb'
        client = RecombeeClient(RECOMBEE_DATABASE_ID, RECOMBEE_PRIVATE_TOKEN)

        try:
            if options['reset']:
                self.stdout.write('Recombee 데이터베이스를 초기화합니다...')
                try:
                    client.send(ResetDatabase())
                    self.stdout.write(self.style.SUCCESS('데이터베이스가 초기화되었습니다.'))
                    # 데이터베이스 리셋 완료를 위해 충분한 시간 대기
                    import time
                    self.stdout.write('데이터베이스 리셋 완료를 기다리는 중... (30초)')
                    time.sleep(30)
                    self.stdout.write('대기 완료. 속성 설정을 시작합니다.')
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'데이터베이스 초기화 중 오류: {e}'))

            # 아이템 속성 설정
            self.stdout.write('아이템 속성을 설정합니다...')
            properties = [
                ('title', 'string'),
                ('author', 'string'),
                ('description', 'string'),
                ('category', 'string'),
                ('publisher', 'string'),
                ('tags', 'set'),
                ('rating', 'double'),
            ]

            for prop_name, prop_type in properties:
                try:
                    client.send(AddItemProperty(prop_name, prop_type))
                    self.stdout.write(f'  ✓ {prop_name} ({prop_type}) 속성 추가됨')
                except Exception as e:
                    if 'already exists' in str(e).lower():
                        self.stdout.write(f'  - {prop_name} 속성이 이미 존재함')
                    else:
                        self.stdout.write(self.style.WARNING(f'  ✗ {prop_name} 속성 추가 실패: {e}'))

            # 책 데이터 동기화
            self.stdout.write('\n책 데이터를 동기화합니다...')
            books = Book.objects.select_related('author', 'category').all()
            
            for book in books:
                try:
                    # 책의 태그 정보 수집
                    tag_ratings = TagRating.objects.filter(book=book).select_related('tag')
                    tags = list(set([rating.tag.name for rating in tag_ratings]))
                    
                    item_id = str(book.id)
                    
                    # 아이템 추가
                    try:
                        client.send(AddItem(item_id))
                    except Exception as e:
                        if 'already exists' in str(e).lower():
                            pass  # 이미 존재하는 아이템은 무시
                        else:
                            raise e
                    
                    # 아이템 속성 설정
                    client.send(SetItemValues(
                        item_id,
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
                    
                    self.stdout.write(f'  ✓ 책 "{book.title}" 동기화 완료')
                    
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'  ✗ 책 "{book.title}" 동기화 실패: {e}'))

            # 사용자 상호작용 데이터 동기화
            self.stdout.write('\n사용자 상호작용 데이터를 동기화합니다...')
            User = get_user_model()
            users = User.objects.all()
            
            # 사용자 추가
            for user in users:
                try:
                    client.send(AddUser(str(user.id)))
                    self.stdout.write(f'  ✓ 사용자 {user.email} 추가됨')
                except Exception as e:
                    if 'already exists' in str(e).lower():
                        self.stdout.write(f'  - 사용자 {user.email}가 이미 존재함')
                    else:
                        self.stdout.write(self.style.WARNING(f'  ✗ 사용자 {user.email} 추가 실패: {e}'))

            # 태그 평가를 상호작용으로 추가
            tag_ratings = TagRating.objects.select_related('user', 'book', 'tag').all()
            interaction_count = 0
            
            for rating in tag_ratings:
                try:
                    user_id = str(rating.user.id)
                    item_id = str(rating.book.id)
                    
                    # 태그 평가를 긍정적 상호작용으로 추가
                    client.send(AddRating(
                        user_id, 
                        item_id, 
                        rating=1.0,  # 태그를 선택했다는 것은 긍정적 평가
                        timestamp=rating.created_at.timestamp()
                    ))
                    
                    interaction_count += 1
                    
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'  ✗ 상호작용 추가 실패: {e}'))

            self.stdout.write(f'  ✓ {interaction_count}개의 상호작용이 추가되었습니다')

            # 추천 모델 학습 시작
            self.stdout.write('\n추천 모델 학습을 시작합니다...')
            try:
                # 모델 학습을 위한 여러 시도
                
                # 1. 첫 번째 추천 요청으로 모델 학습 트리거
                if users.exists():
                    first_user = users.first()
                    try:
                        client.send(RecommendItemsToUser(str(first_user.id), 1))
                        self.stdout.write('사용자 기반 모델 학습 트리거 성공')
                    except Exception as e:
                        self.stdout.write(f'사용자 기반 학습 실패: {e}')
                
                # 2. 콘텐츠 기반 추천 트리거
                if books.exists():
                    first_book = books.first()
                    try:
                        client.send(RecommendItemsToItem(str(first_book.id), 1))
                        self.stdout.write('아이템 기반 모델 학습 트리거 성공')
                    except Exception as e:
                        self.stdout.write(f'아이템 기반 학습 실패: {e}')
                
                # 3. 전체 추천 트리거
                try:
                    client.send(RecommendUsers(str(books.first().id), 1))
                    self.stdout.write('전체 추천 모델 학습 트리거 성공')
                except Exception as e:
                    self.stdout.write(f'전체 추천 학습 실패: {e}')
                
                self.stdout.write(self.style.SUCCESS('추천 모델 학습이 시작되었습니다.'))
                self.stdout.write('모델 학습에는 몇 분이 소요될 수 있습니다.')
                self.stdout.write('추천이 정상적으로 작동하려면 충분한 상호작용 데이터가 필요합니다.')
                
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'모델 학습 시작 실패: {e}'))

            self.stdout.write(self.style.SUCCESS('\n✅ Recombee 설정이 완료되었습니다!'))
            self.stdout.write(f'📊 동기화된 데이터:')
            self.stdout.write(f'   - 책: {books.count()}권')
            self.stdout.write(f'   - 사용자: {users.count()}명')
            self.stdout.write(f'   - 상호작용: {interaction_count}개')

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Recombee 설정 중 오류가 발생했습니다: {e}'))
            logger.error(f'Recombee 설정 오류: {e}') 