# 📚 BookBok 하이브리드 추천 시스템 사용 가이드

## 🎯 시스템 개요
BookBok은 콘텐츠 기반 필터링과 협업 필터링을 결합한 하이브리드 추천 시스템을 사용합니다.

## ⚙️ 현재 설정 (최적화된 동기 처리)
**최적화된 동기 처리 방식**으로 설정되어 있어 태그 추가 시 빠르고 안정적으로 Recombee에 반영됩니다.

### 설정 확인
`bookbok/settings.py`:
```python
RECOMBEE_USE_ASYNC = False  # 최적화된 동기 처리
```

### 성능 개선 사항
- **409 에러 해결**: 중복 평가 충돌 방지
- **API 호출 최적화**: 최대 3회 호출로 제한
- **에러 처리 개선**: Recombee 오류와 DB 작업 분리
- **배치 처리**: Signal 제어로 중복 호출 방지

## 🚀 빠른 시작

### 1. 기본 실행
```bash
# 가상환경 활성화
source venv/Scripts/activate

# Django 서버 실행
python manage.py runserver
```

### 2. 추천 시스템 초기 설정 (선택사항)
```bash
# Recombee에 모든 책 데이터 동기화
python manage.py setup_recombee

# 모델 학습 실행
python manage.py train_recombee
```

## 🔄 비동기 처리 활성화 (고급 사용자용)

### 1. 설정 변경
`bookbok/settings.py`에서:
```python
RECOMBEE_USE_ASYNC = True  # 비동기 처리 활성화
```

### 2. Redis 설치 및 실행
Windows 환경에서 Redis 설치:
```bash
# Docker 사용 (권장)
docker run -d --name redis-server -p 6379:6379 redis:latest

# 또는 PowerShell 스크립트 실행
./install_redis.ps1
```

### 3. Celery 워커 실행
```bash
# Windows 배치 파일 사용
./run_celery.bat

# 또는 직접 실행
celery -A bookbok worker --loglevel=info --pool=solo
```

## 📊 추천 시스템 특징

### 로그인 사용자
1. **협업 필터링** (50%): 사용자 태그 평가 기반 개인화 추천
2. **콘텐츠 기반 - 카테고리**: 선호 카테고리의 고평점 책 추천
3. **콘텐츠 기반 - 작가**: 선호 작가의 다른 작품 추천
4. **고평점 책**: 전체 평점 4.0 이상 책들
5. **일반 추천**: 높은 다양성의 전체 추천

### 비로그인 사용자
- 카테고리별 균형잡힌 고평점 책 추천
- 다양한 장르에서 인기 도서 제공

## 🏷️ 태그 시스템
- 사용자가 책에 태그를 추가하면 즉시 추천 시스템에 반영
- 동기 처리: 빠른 응답, 간단한 설정
- 비동기 처리: 서버 부하 감소, Redis/Celery 설정 필요

## 🛠️ 문제 해결

### 태그 추가 시 무한 로딩
1. **현재 설정 확인**: `RECOMBEE_USE_ASYNC = False`로 설정되어 있는지 확인
2. **네트워크 연결**: Recombee API 연결 상태 확인
3. **로그 확인**: Django 로그에서 오류 메시지 확인

### 추천 결과가 없음
1. **데이터 동기화**: `python manage.py sync_books_to_recombee` 실행
2. **사용자 상호작용**: `python manage.py sync_user_interactions` 실행
3. **모델 학습**: `python manage.py train_recombee` 실행

## 📈 성능 모니터링
- Django 로그에서 추천 성능 확인
- Recombee 대시보드에서 API 사용량 모니터링
- 비동기 처리 시 Celery 로그 확인

## 🔧 개발자 도구
- `test_celery.py`: Celery 설정 테스트
- `train_recombee.py`: 모델 학습 및 테스트
- `setup_recombee.py`: 초기 설정 및 데이터 동기화 