# 📚 BookBok - AI 기반 도서 추천 웹 서비스

## 1. 프로젝트 개요 
AI 기술을 활용한 개인화 도서 추천 플랫폼으로, 사용자의 독서 취향을 분석하여 맞춤형 도서를 추천하고 독서 커뮤니티 기능을 제공합니다.

**핵심 키워드**: AI 추천 시스템, 개인화, 독서 커뮤니티, 태그 기반 분류, 비동기 처리

## 2. 팀원 정보 및 업무 분담 내역
- **팀 프로젝트**: 개인 개발 프로젝트
- **개발자**: Full-Stack 개발 (Frontend + Backend + AI 통합)

## 3. 서비스 목표 및 구현 정도
### 목표했던 기능
- [x] 사용자 인증 시스템 (Google OAuth 포함)
- [x] 도서 검색 및 상세 정보 조회
- [x] AI 기반 개인화 추천 시스템 (Recombee API)
- [x] 태그 기반 도서 분류 및 필터링
- [x] 독서 목록 관리 (읽은 책, 읽고 싶은 책)
- [x] 도서 리뷰 및 평점 시스템
- [x] 명언 수집 및 공유 기능
- [x] AI 자동 댓글 생성 (OpenAI GPT)
- [x] 비동기 백그라운드 처리 (Celery + Redis)
- [x] 반응형 웹 디자인

### 실제 구현 정도
**완료된 기능**: 100% (모든 핵심 기능 구현 완료)

## 4. 데이터베이스 모델링 (ERD)
### 주요 모델 관계
- **User**: 사용자 정보 및 인증
- **Book**: 도서 정보 (제목, 저자, ISBN 등)
- **Author**: 저자 정보
- **Tag**: 도서 태그 분류
- **Quote**: 명언 및 인용구
- **Thread**: 커뮤니티 게시글
- **BookTag**: 도서-태그 다대다 관계
- **UserBook**: 사용자-도서 관계 (읽은 책, 읽고 싶은 책)

## 5. 도서 추천 알고리즘 기술 설명
### 사용된 알고리즘
- **Recombee API**: 협업 필터링 기반 추천 엔진
- **태그 기반 필터링**: 사용자 선호 태그 분석
- **평점 기반 추천**: 사용자 평점 패턴 분석

### 선택 이유
- **확장성**: 사용자 증가에 따른 추천 정확도 향상
- **실시간 처리**: 즉시 반영되는 사용자 행동 분석
- **다양성**: 여러 추천 방식의 조합으로 추천 다양성 확보

## 6. 핵심 기능 설명
### 주요 기능
1. **스마트 도서 추천**: AI 기반 개인화 추천
2. **태그 시스템**: 자동 태그 생성 및 분류
3. **독서 관리**: 개인 독서 목록 및 진행 상황 추적
4. **커뮤니티**: 독서 토론 및 리뷰 공유
5. **명언 컬렉션**: 도서별 명언 수집 및 공유
6. **AI 댓글**: 자동 댓글 생성으로 활발한 커뮤니티 조성

## 7. 생성형 AI 활용
### OpenAI GPT API
- **용도**: 자동 댓글 생성, 도서 태그 추천
- **프롬프트 설계**: 도서 내용 기반 맞춤형 댓글 생성
- **결과**: 커뮤니티 활성화 및 사용자 참여도 증가
- **한계**: API 비용 및 응답 시간 고려 필요

### Recombee 추천 엔진
- **용도**: 개인화 도서 추천
- **데이터**: 사용자 행동, 평점, 태그 선호도
- **결과**: 높은 추천 정확도 및 사용자 만족도

## 8. 느낀점 및 후기
### 개발 과정에서 배운 점
- **비동기 처리**: Celery와 Redis를 활용한 백그라운드 작업
- **API 통합**: 외부 AI 서비스와의 효율적인 연동 방법
- **성능 최적화**: 대용량 데이터 처리 및 응답 시간 개선
- **사용자 경험**: 직관적인 UI/UX 설계의 중요성

### 향후 개선 방향
- 추천 알고리즘 정확도 향상
- 모바일 앱 개발
- 소셜 기능 확장
- 다국어 지원

## 9. 배포 서버 URL
- **개발 환경**: 로컬 개발 서버
- **배포 방식**: Docker 컨테이너화 준비 완료
- **향후 계획**: AWS/Vercel 배포 예정

## 10. 실행 방법

### 사전 요구사항
- Python 3.9+
- Node.js 18+
- Redis Server
- Git

### 백엔드 설정
```bash
# 프로젝트 클론
git clone <repository-url>
cd final-pjt/back

# 가상환경 생성 및 활성화
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
# 또는 venv\Scripts\activate  # Windows CMD

# 패키지 설치
pip install -r requirements.txt

# 환경변수 설정 (.env 파일 생성)
# OPENAI_API_KEY=your_openai_api_key
# RECOMBEE_DATABASE_ID=your_recombee_db_id
# RECOMBEE_PRIVATE_TOKEN=your_recombee_token

# 데이터베이스 마이그레이션
python manage.py migrate

# Django 서버 실행
python manage.py runserver
```

### 프론트엔드 설정
```bash
cd final-pjt/front

# 패키지 설치
npm install

# 개발 서버 실행
npm run dev
```

### Redis 및 Celery 설정 (Windows)
```bash
# Redis 설치 (Docker 권장)
docker run -d --name redis-server -p 6379:6379 redis:latest

# Celery 워커 실행 (새 터미널)
cd final-pjt/back
source venv/Scripts/activate
celery -A bookbok worker --loglevel=info --pool=solo
```

### 접속 정보
- **프론트엔드**: http://localhost:5173
- **백엔드 API**: http://localhost:8000
- **Celery 모니터링**: http://localhost:5555 (Flower 설치 시)

## 11. 기술 스택
### Frontend
- **Vue 3**: 프론트엔드 프레임워크
- **Pinia**: 상태 관리
- **Vue Router**: 라우팅
- **Axios**: HTTP 클라이언트
- **Vite**: 빌드 도구

### Backend
- **Django 4.2**: 웹 프레임워크
- **Django REST Framework**: API 개발
- **SQLite**: 데이터베이스 (개발용)
- **Celery**: 비동기 작업 처리
- **Redis**: 메시지 브로커 및 캐시

### AI & External APIs
- **OpenAI GPT**: 자동 댓글 생성
- **Recombee**: 추천 시스템
- **Google OAuth**: 소셜 로그인

### DevOps & Tools
- **Git**: 버전 관리
- **Docker**: 컨테이너화 (Redis)
- **Postman**: API 테스트

## 12. 주요 특징
### 기술적 특징
- **비동기 처리**: 사용자 경험 향상을 위한 백그라운드 작업
- **실시간 추천**: 사용자 행동 기반 즉시 추천 업데이트
- **확장 가능한 아키텍처**: 마이크로서비스 지향 설계
- **반응형 디자인**: 모든 디바이스에서 최적화된 사용자 경험

### 사용자 경험
- **직관적 인터페이스**: 간단하고 명확한 네비게이션
- **개인화**: 사용자별 맞춤 콘텐츠 제공
- **커뮤니티**: 독서 애호가들 간의 활발한 소통 공간
- **AI 지원**: 스마트한 추천 및 자동화된 콘텐츠 생성