# 📚 BookBok 비동기 시스템 설정 가이드 (Windows)

## 🎯 개요
BookBok 프로젝트에서 Celery + Redis를 사용한 비동기 추천 시스템을 Windows 환경에서 설정하는 완전한 가이드입니다.

## 🔧 사전 요구사항

### 1. Python 3.9+ 설치
- [Python 공식 웹사이트](https://www.python.org/downloads/)에서 최신 버전 다운로드
- 설치 시 "Add Python to PATH" 체크 필수

### 2. Git Bash 또는 PowerShell 설치
- Git Bash (권장): [Git for Windows](https://git-scm.com/download/win)
- 또는 Windows PowerShell 5.0+

## 🚀 설치 단계

### 1단계: 프로젝트 클론 및 가상환경 설정

```bash
# 프로젝트 클론
git clone <your-repository-url>
cd final-pjt/back

# 가상환경 생성 및 활성화
python -m venv venv
source venv/Scripts/activate  # Git Bash
# 또는
venv\Scripts\activate  # CMD/PowerShell
```

### 2단계: 패키지 설치

```bash
# 모든 필요 패키지 설치
pip install -r requirements.txt

# 설치 확인
python -c "import celery; print('Celery 버전:', celery.__version__)"
python -c "import redis; print('Redis 클라이언트 설치 완료')"
```

### 3단계: Redis 설치 및 실행

#### 옵션 1: Docker (권장)
```bash
# Redis 컨테이너 실행
docker run -d --name redis-server -p 6379:6379 redis:latest

# 연결 확인
docker exec redis-server redis-cli ping
```

#### 옵션 2: Chocolatey
```powershell
# 관리자 권한 PowerShell에서 실행
# Chocolatey 설치
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Redis 설치
choco install redis-64

# Redis 서비스 시작
redis-server
```

#### 옵션 3: WSL (Windows Subsystem for Linux)
```bash
# WSL Ubuntu에서 실행
sudo apt update
sudo apt install redis-server
sudo service redis-server start

# 연결 확인
redis-cli ping
```

#### 옵션 4: 수동 설치
1. [Redis Windows Releases](https://github.com/microsoftarchive/redis/releases)에서 최신 버전 다운로드
2. 압축 해제 후 `redis-server.exe` 실행

### 4단계: Django 설정 확인

```bash
# Django 프로젝트 설정 확인
python manage.py check

# 데이터베이스 마이그레이션 (필요시)
python manage.py migrate
```

### 5단계: Celery 테스트

```bash
# Celery 설정 확인
python manage.py shell -c "from bookbok.celery import app; print('Celery 앱 로드 성공')"

# Redis 연결 확인
redis-cli ping
# 응답: PONG
```

## 🔄 실행 방법

### 1. Django 서버 실행 (터미널 1)
```bash
# 가상환경 활성화 후
source venv/Scripts/activate
python manage.py runserver
```

### 2. Celery 워커 실행 (터미널 2)
```bash
# 방법 1: 배치 파일 사용 (Windows)
run_celery.bat

# 방법 2: 직접 실행
source venv/Scripts/activate
celery -A bookbok worker --loglevel=info --pool=solo
```

### 3. Redis 서버 실행 확인
```bash
redis-cli ping
# 응답: PONG (정상)
```

## 📊 모니터링 (선택사항)

### Flower 설치 및 실행
```bash
# Flower 설치 (이미 requirements.txt에 포함)
pip install flower

# Flower 웹 UI 실행 (터미널 3)
celery -A bookbok flower

# 브라우저에서 접속: http://localhost:5555
```

## 🧪 동작 테스트

### 1. Django Shell에서 태스크 테스트
```python
python manage.py shell

# 다음 코드 실행:
from books.tasks import update_book_tags_async

# 태스크 실행 (book_id는 실제 존재하는 ID 사용)
result = update_book_tags_async.delay(1)
print(f"태스크 ID: {result.id}")
print(f"상태: {result.status}")
```

### 2. 웹 UI에서 테스트
1. 웹 브라우저에서 BookBok 사이트 접속
2. 로그인 후 책에 태그 추가
3. 태그가 즉시 반영되는지 확인
4. Celery 워커 로그에서 백그라운드 처리 확인

## 🐛 문제 해결

### 1. "No module named 'celery'" 오류
```bash
# 가상환경 활성화 확인
source venv/Scripts/activate

# 패키지 재설치
pip install celery redis
```

### 2. Redis 연결 오류
```bash
# Redis 서버 실행 확인
redis-cli ping

# Windows 방화벽 확인
# Redis 포트 6379가 열려있는지 확인
```

### 3. Celery 워커 시작 실패
```bash
# 로그 레벨을 높여서 디버깅
celery -A bookbok worker --loglevel=debug --pool=solo

# Django 설정 확인
python manage.py check
```

### 4. Windows 환경 특이사항
- `--pool=solo` 옵션 필수 (Windows에서 기본 풀 사용 시 문제 발생)
- 일부 터미널에서 색상 출력 문제 시 `--without-color` 옵션 사용

## 📋 체크리스트

### 설치 완료 확인
- [ ] Python 3.9+ 설치됨
- [ ] 가상환경 생성 및 활성화
- [ ] requirements.txt 패키지 모두 설치
- [ ] Redis 서버 실행 중 (`redis-cli ping` 응답 확인)
- [ ] Django 프로젝트 정상 실행 (`python manage.py check`)
- [ ] Celery 앱 로드 성공

### 실행 확인
- [ ] Django 서버 실행 (포트 8000)
- [ ] Celery 워커 실행 중
- [ ] Redis 연결 정상
- [ ] 태그 추가 시 즉시 응답
- [ ] Celery 로그에서 백그라운드 태스크 실행 확인

## 🔧 유용한 명령어

```bash
# 가상환경 활성화 (매번 실행)
source venv/Scripts/activate

# 모든 서비스 상태 확인
redis-cli ping
python manage.py check
celery -A bookbok inspect active

# 태스크 큐 상태 확인
celery -A bookbok inspect stats

# Redis 모니터링
redis-cli monitor

# Celery 워커 중지
# Ctrl+C 또는 터미널 종료
```

## 📞 지원

문제가 발생하거나 추가 도움이 필요한 경우:
1. 이 문서의 문제 해결 섹션 확인
2. Django 및 Celery 로그 확인
3. GitHub Issues 생성

---
📝 **참고**: 이 설정은 개발 환경용입니다. 프로덕션 환경에서는 Redis 클러스터링, 모니터링, 로그 관리 등 추가 설정이 필요합니다. 