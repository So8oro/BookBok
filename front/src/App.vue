<template>
  <div id="app">
    <!-- 헤더 네비게이션 -->
    <header class="header">
      <nav class="navbar">
        <div class="nav-brand">
          <RouterLink :to="{name: 'main'}" class="brand-link">
            📚 북복
          </RouterLink>
        </div>
        
        <div class="nav-links">
          <RouterLink :to="{name: 'main'}" class="nav-link">홈</RouterLink>
          <RouterLink :to="{name: 'threads'}" class="nav-link">쓰레드</RouterLink>
          <RouterLink :to="{name: 'books'}" class="nav-link">도서 목록</RouterLink>
          <RouterLink :to="{name: 'authors'}" class="nav-link">작가 목록</RouterLink>
        </div>

        <div class="nav-auth">
          <template v-if="auth.isAuthenticated">
            <RouterLink :to="{name: 'mypage'}" class="nav-link mypage-link">
              <span class="mypage-icon">👤</span>
              마이페이지
            </RouterLink>
            <span class="user-greeting">{{ auth.user.nickname }}님 환영합니다! 🎉</span>
            <button @click="logout" class="logout-btn">로그아웃</button>
          </template>
          <template v-else>
            <RouterLink :to="{name: 'login'}" class="auth-link">로그인</RouterLink>
            <RouterLink :to="{name: 'register'}" class="auth-link register">회원가입</RouterLink>
          </template>
        </div>
      </nav>
    </header>

    <!-- 메인 컨텐츠 -->
    <main class="main-content">
      <RouterView/>
    </main>

    <!-- 푸터 -->
    <footer class="footer">
      <p>📖 북복 - 책을 읽으면 복이 온다 ✨</p>
    </footer>
  </div>
</template>

<script setup>
  import { useAuthStore } from '@/stores/auth'
  import { useRouter } from 'vue-router'

  const router = useRouter()
  const auth = useAuthStore()

  const logout = () => {
    auth.logout()
    router.push('/login')
  }
</script>

<style>
/* 전역 스타일 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  color: #333;
}

#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

/* 헤더 스타일 */
.header {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  box-shadow: 0 2px 20px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.navbar {
  max-width: 1200px;
  margin: 0 auto;
  padding: 1rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 2rem;
}

.nav-brand .brand-link {
  font-size: 1.8rem;
  font-weight: bold;
  text-decoration: none;
  color: #4a5568;
  transition: color 0.3s ease;
}

.nav-brand .brand-link:hover {
  color: #667eea;
}

.nav-links {
  display: flex;
  gap: 2rem;
  flex: 1;
  justify-content: center;
}

.nav-link {
  text-decoration: none;
  color: #4a5568;
  font-weight: 500;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  transition: all 0.3s ease;
  position: relative;
}

.nav-link:hover {
  color: #667eea;
  background-color: rgba(102, 126, 234, 0.1);
}

.nav-link.router-link-active {
  color: #667eea;
  background-color: rgba(102, 126, 234, 0.15);
}

.nav-auth {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.user-greeting {
  color: #4a5568;
  font-weight: 500;
  padding: 0.5rem;
}

.logout-btn {
  background: linear-gradient(135deg, #ff6b6b, #ee5a24);
  color: white;
  border: none;
  padding: 0.5rem 1.5rem;
  border-radius: 25px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 10px rgba(238, 90, 36, 0.3);
}

.logout-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(238, 90, 36, 0.4);
}

.auth-link {
  text-decoration: none;
  color: #4a5568;
  font-weight: 500;
  padding: 0.5rem 1.5rem;
  border-radius: 25px;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.auth-link:hover {
  color: #667eea;
  border-color: #667eea;
}

.auth-link.register {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  border-color: transparent;
}

.auth-link.register:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
  color: white;
}

.mypage-link {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white !important;
  border-radius: 20px;
  padding: 0.5rem 1rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  box-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
}

.mypage-link:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
  background: linear-gradient(135deg, #5a67d8, #6b46c1);
}

.mypage-icon {
  font-size: 1rem;
}

/* 메인 컨텐츠 */
.main-content {
  flex: 1;
  padding: 2rem 0;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}

/* 푸터 */
.footer {
  background: rgba(255, 255, 255, 0.9);
  text-align: center;
  padding: 2rem;
  color: #4a5568;
  font-weight: 500;
  margin-top: auto;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .navbar {
    flex-direction: column;
    gap: 1rem;
    padding: 1rem;
  }
  
  .nav-links {
    order: 3;
    width: 100%;
    justify-content: center;
    flex-wrap: wrap;
    gap: 1rem;
  }
  
  .nav-auth {
    order: 2;
    flex-wrap: wrap;
    justify-content: center;
  }
  
  .user-greeting {
    text-align: center;
    width: 100%;
  }
  
  .main-content {
    padding: 1rem;
  }
}

/* 공통 카드 스타일 */
.card {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  padding: 2rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s ease;
}

.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
}

/* 공통 버튼 스타일 */
.btn {
  padding: 0.75rem 2rem;
  border: none;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  text-decoration: none;
  display: inline-block;
  text-align: center;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.9);
  color: #4a5568;
  border: 2px solid #e2e8f0;
}

.btn-secondary:hover {
  background: white;
  border-color: #667eea;
  color: #667eea;
}

/* 입력 필드 스타일 */
.form-input {
  width: 100%;
  padding: 1rem;
  border: 2px solid #e2e8f0;
  border-radius: 10px;
  font-size: 1rem;
  transition: all 0.3s ease;
  background: rgba(255, 255, 255, 0.9);
}

.form-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* 제목 스타일 */
h1, h2, h3 {
  color: #2d3748;
  margin-bottom: 1rem;
}

h1 {
  font-size: 2.5rem;
  font-weight: 700;
  text-align: center;
  margin-bottom: 2rem;
  color: white;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
  background: linear-gradient(135deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  position: relative;
}

h1::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.9);
  border-radius: 15px;
  z-index: -1;
  padding: 1rem;
  margin: -1rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

/* subtitle 스타일 */
.books-subtitle, .subtitle {
  color: white !important;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.5);
  background: rgba(255, 255, 255, 0.1);
  padding: 0.5rem 1rem;
  border-radius: 25px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  display: inline-block;
  margin-top: 1rem;
}

/* 로딩 애니메이션 */
.loading {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 3rem;
  color: #4a5568;
  font-size: 1.2rem;
}

.loading::after {
  content: '';
  width: 20px;
  height: 20px;
  border: 2px solid #e2e8f0;
  border-top: 2px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-left: 1rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>