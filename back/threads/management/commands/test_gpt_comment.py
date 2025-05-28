from django.core.management.base import BaseCommand
from threads.models import Thread
from threads.tasks import generate_gpt_comment

class Command(BaseCommand):
    help = 'GPT 댓글 생성 기능을 테스트합니다'

    def add_arguments(self, parser):
        parser.add_argument(
            '--thread-id',
            type=int,
            help='테스트할 쓰레드 ID',
        )

    def handle(self, *args, **options):
        thread_id = options.get('thread_id')
        
        if thread_id:
            try:
                thread = Thread.objects.get(id=thread_id)
                self.stdout.write(f'쓰레드 "{thread.title}"에 대한 GPT 댓글 생성을 시작합니다...')
                
                # 비동기 태스크 실행
                result = generate_gpt_comment.delay(thread_id)
                self.stdout.write(f'태스크 ID: {result.id}')
                self.stdout.write('GPT 댓글 생성 태스크가 큐에 추가되었습니다.')
                
            except Thread.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f'쓰레드 ID {thread_id}를 찾을 수 없습니다.')
                )
        else:
            # 가장 최근 쓰레드에 대해 테스트
            try:
                latest_thread = Thread.objects.latest('created_at')
                self.stdout.write(f'가장 최근 쓰레드 "{latest_thread.title}"에 대한 GPT 댓글 생성을 시작합니다...')
                
                result = generate_gpt_comment.delay(latest_thread.id)
                self.stdout.write(f'태스크 ID: {result.id}')
                self.stdout.write('GPT 댓글 생성 태스크가 큐에 추가되었습니다.')
                
            except Thread.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR('테스트할 쓰레드가 없습니다.')
                ) 