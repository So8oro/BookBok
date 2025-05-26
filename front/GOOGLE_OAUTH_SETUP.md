# 🔐 Google OAuth 설정 가이드

## 1. Google Cloud Console 설정

### 1.1 프로젝트 생성 및 설정
1. [Google Cloud Console](https://console.cloud.google.com/)에 접속
2. 새 프로젝트 생성 또는 기존 프로젝트 선택
3. "API 및 서비스" > "라이브러리"로 이동
4. "Google+ API" 검색하여 활성화

### 1.2 OAuth 2.0 클라이언트 ID 생성
1. "API 및 서비스" > "사용자 인증 정보"로 이동
2. "사용자 인증 정보 만들기" > "OAuth 2.0 클라이언트 ID" 선택
3. 애플리케이션 유형: **"웹 애플리케이션"** 선택
4. 이름: `북복 웹 애플리케이션` (원하는 이름 입력)

### 1.3 승인된 도메인 설정
**승인된 JavaScript 원본**에 다음 URL들을 추가:
```
http://localhost:5173
http://127.0.0.1:5173
http://localhost:3000
```

**승인된 리디렉션 URI**에 다음 URL들을 추가:
```
http://localhost:5173
http://localhost:5173/login
http://localhost:5173/register
```

### 1.4 클라이언트 ID 복사
- 생성된 클라이언트 ID를 복사하세요
- 형태: `xxxxxxxxx-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.apps.googleusercontent.com`

## 2. 프론트엔드 설정

### 2.1 환경 변수 설정
`.env` 파일에서 다음 값을 수정:
```env
VITE_GOOGLE_CLIENT_ID=여기에_실제_구글_클라이언트_ID_입력
```

실제 클라이언트 ID로 교체:
```env
VITE_GOOGLE_CLIENT_ID=123456789-abcdefghijklmnopqrstuvwxyz.apps.googleusercontent.com
```

### 2.2 개발 서버 재시작
```bash
npm run dev
```

## 3. 백엔드 설정 (Django)

### 3.1 필요한 패키지 설치
```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2
pip install django-allauth
```

### 3.2 Django 설정
`settings.py`에 추가:
```python
INSTALLED_APPS = [
    # ... 기존 앱들
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
]

# Google OAuth 설정
SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': [
            'profile',
            'email',
        ],
        'AUTH_PARAMS': {
            'access_type': 'online',
        }
    }
}

# Google OAuth 클라이언트 설정
GOOGLE_OAUTH2_CLIENT_ID = '여기에_구글_클라이언트_ID_입력'
GOOGLE_OAUTH2_CLIENT_SECRET = '여기에_구글_클라이언트_시크릿_입력'
```

### 3.3 API 엔드포인트 구현
`views.py`에 Google 로그인 처리 뷰 추가 필요

## 4. 문제 해결

### 4.1 일반적인 오류들

**401: invalid_client**
- 클라이언트 ID가 잘못되었거나 설정되지 않음
- `.env` 파일의 `VITE_GOOGLE_CLIENT_ID` 확인

**403: access_denied**
- 승인된 도메인이 설정되지 않음
- Google Cloud Console에서 승인된 JavaScript 원본 확인

**Origin이 허용되지 않음**
- 현재 도메인이 승인된 원본에 없음
- `http://localhost:5173` 등이 제대로 설정되었는지 확인

### 4.2 디버깅 팁
1. 브라우저 개발자 도구의 Console 탭에서 오류 메시지 확인
2. Network 탭에서 요청/응답 확인
3. Google Cloud Console의 "API 및 서비스" > "사용자 인증 정보"에서 설정 재확인

## 5. 보안 주의사항

- `.env` 파일을 Git에 커밋하지 마세요
- 프로덕션 환경에서는 실제 도메인으로 승인된 원본 설정
- 클라이언트 시크릿은 백엔드에서만 사용하고 프론트엔드에 노출하지 마세요

---

💡 **팁**: 설정이 완료되면 개발 서버를 재시작하고 브라우저 캐시를 지워보세요! 