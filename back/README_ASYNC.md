# 📚 BookBok 비동기 Recombee 업데이트 시스템

## 🎯 개요
사용자가 책에 태그를 추가할 때 Recombee 업데이트를 비동기적으로 처리하여 사용자 경험을 향상시킵니다.

## 🔧 시스템 구성요소

### 1. Celery + Redis
- **Celery**: 비동기 태스크 큐 시스템
- **Redis**: 메시지 브로커 및 결과 백엔드

### 2. 비동기 태스크들
- `update_book_tags_async`: 책의 태그 정보를 Recombee에 업데이트
- `sync_tag_rating_to_recombee_async`: 새 태그 평가를 Recombee에 동기화
- `delete_tag_rating_from_recombee_async`: 태그 평가 삭제를 Recombee에 반영
- `periodic_recombee_sync`: 주기적 동기화 (선택사항)

## 🚀 설치 및 실행 방법

### 1. Redis 설치 및 실행
```bash
# Windows (Chocolatey 사용)
choco install redis-64

# 또는 Docker 사용
docker run -d -p 6379:6379 redis:latest

# Redis 서버 실행 확인
redis-cli ping
# 응답: PONG
```

### 2. Python 패키지 설치
```bash
pip install -r requirements.txt
```

### 3. Django 서버 실행
```bash
python manage.py runserver
```

### 4. Celery Worker 실행 (새 터미널)
```bash
# Windows
run_celery.bat

# 또는 직접 실행
celery -A bookbok worker --loglevel=info --pool=solo
```

## 📋 동작 과정

### 사용자가 책에 태그를 추가할 때:
1. **즉시 응답**: 태그가 Django DB에 저장되고 사용자에게 즉시 응답
2. **백그라운드 처리**: Celery가 다음 작업들을 비동기로 수행
   - Recombee에 사용자 평가 추가
   - 책의 태그 목록 업데이트
   - 재시도 로직으로 안정성 보장

### 장점:
- ✅ **빠른 응답**: 사용자는 대기 없이 즉시 결과 확인
- ✅ **안정성**: 실패 시 자동 재시도 (최대 3회)
- ✅ **스케일링**: 여러 워커로 처리량 증가 가능
- ✅ **모니터링**: 태스크 상태 및 로그 추적 가능

## 🔍 모니터링

### 1. Celery 태스크 상태 확인
```python
from books.tasks import update_book_tags_async

# 태스크 실행
result = update_book_tags_async.delay(book_id=1)

# 상태 확인
print(result.status)  # PENDING, SUCCESS, FAILURE 등
print(result.result)  # 결과 또는 오류 메시지
```

### 2. 로그 확인
```bash
# Django 로그
tail -f logs/django.log

# Celery 워커 로그
# 워커 실행 시 콘솔에서 실시간 확인 가능
```

### 3. Redis 상태 확인
```bash
redis-cli info
redis-cli monitor  # 실시간 명령 모니터링
```

## ⚙️ 설정 옵션

### Django settings.py
```python
# 개발 환경에서 동기 실행을 원하는 경우
CELERY_TASK_ALWAYS_EAGER = True

# 프로덕션 환경에서는 비동기 실행
CELERY_TASK_ALWAYS_EAGER = False
```

### 재시도 설정
```python
# tasks.py에서 각 태스크별 재시도 설정 가능
@shared_task(bind=True, max_retries=3)
def update_book_tags_async(self, book_id):
    # 재시도 간격: 60초, 120초, 240초
    raise self.retry(exc=exc, countdown=60 * (2 ** self.request.retries))
```

## 🐛 문제 해결

### 1. Redis 연결 오류
```bash
# Redis 실행 확인
redis-cli ping

# 포트 확인
netstat -an | findstr :6379
```

### 2. Celery Worker 시작 실패
```bash
# 의존성 확인
pip install celery redis

# 프로젝트 경로 확인
cd /path/to/your/project
celery -A bookbok worker --loglevel=debug
```

### 3. 태스크 실행 실패
- Django 로그 확인
- Recombee API 키 및 데이터베이스 ID 확인
- 네트워크 연결 확인

## 📈 성능 최적화

### 1. 여러 워커 실행
```bash
# 4개 워커 프로세스로 실행
celery -A bookbok worker --loglevel=info --concurrency=4
```

### 2. 특정 큐만 처리
```python
# 태스크에 큐 지정
@shared_task(bind=True, queue='recombee_updates')
def update_book_tags_async(self, book_id):
    pass

# 워커에서 특정 큐만 처리
celery -A bookbok worker --loglevel=info -Q recombee_updates
```

### 3. 주기적 태스크 (선택사항)
```bash
# Celery Beat 실행 (스케줄러)
celery -A bookbok beat --loglevel=info
```

## 🚀 프로덕션 배포 시 고려사항

1. **Redis 클러스터링**: 고가용성을 위한 Redis 센티널 또는 클러스터
2. **모니터링**: Flower, Prometheus + Grafana 등으로 모니터링
3. **로그 관리**: ELK 스택 등으로 중앙화된 로그 관리
4. **오토스케일링**: Kubernetes 등에서 워커 수 자동 조절 