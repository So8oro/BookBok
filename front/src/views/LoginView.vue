<!-- src/views/LoginView.vue -->
<template>
  <div class="login-container">
    <div class="login-card card">
      <div class="login-header">
        <div class="login-icon">📚</div>
        <h1>북복에 로그인</h1>
        <p class="login-subtitle">책과 함께하는 특별한 여정을 계속하세요</p>
      </div>

      <form @submit.prevent="handleLogin" class="login-form">
        <div class="form-group">
          <label for="email">📧 이메일</label>
          <input 
            id="email"
            v-model="email" 
            type="email" 
            placeholder="example@email.com" 
            required 
            class="form-input"
            :class="{ 'error': emailError }"
          />
          <span v-if="emailError" class="error-message">{{ emailError }}</span>
        </div>

        <div class="form-group">
          <label for="password">🔒 비밀번호</label>
          <div class="password-input-group">
            <input 
              id="password"
              v-model="password" 
              :type="showPassword ? 'text' : 'password'" 
              placeholder="비밀번호를 입력하세요" 
              required 
              class="form-input"
              :class="{ 'error': passwordError }"
            />
            <button 
              type="button" 
              @click="showPassword = !showPassword" 
              class="password-toggle"
            >
              {{ showPassword ? '🙈' : '👁️' }}
            </button>
          </div>
          <span v-if="passwordError" class="error-message">{{ passwordError }}</span>
        </div>

        <button 
          type="submit" 
          class="btn btn-primary login-btn" 
          :disabled="isLoading"
        >
          <span v-if="isLoading">로그인 중...</span>
          <span v-else>✨ 로그인</span>
        </button>
      </form>

      <div class="login-divider" v-if="isGoogleLoginEnabled">
        <span>또는</span>
      </div>

      <div class="social-login" v-if="isGoogleLoginEnabled">
        <GoogleLogin 
          :callback="handleGoogleCallback"
          class="btn btn-google"
        >
          <template #default>
            <img src="https://developers.google.com/identity/images/g-logo.png" alt="Google" class="google-icon">
            구글로 로그인
          </template>
        </GoogleLogin>
      </div>

      <div v-else class="google-setup-notice">
        <p>💡 구글 로그인을 사용하려면 관리자에게 문의하세요.</p>
      </div>

      <div class="login-footer">
        <p>아직 북복 회원이 아니신가요?</p>
        <RouterLink :to="{ name: 'register' }" class="register-link">
          🚀 회원가입하기
        </RouterLink>
      </div>
    </div>

    <!-- 배경 장식 -->
    <div class="bg-decoration">
      <div class="floating-book">📖</div>
      <div class="floating-book">📚</div>
      <div class="floating-book">📝</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'
import { GoogleLogin } from 'vue3-google-login'

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const isLoading = ref(false)
const emailError = ref('')
const passwordError = ref('')

const authStore = useAuthStore()
const router = useRouter()

// Google OAuth 설정 확인
const isGoogleLoginEnabled = computed(() => {
  const clientId = import.meta.env.VITE_GOOGLE_CLIENT_ID
  return clientId && clientId !== '여기에_실제_구글_클라이언트_ID_입력'
})

async function handleLogin() {
  // 에러 초기화
  emailError.value = ''
  passwordError.value = ''
  
  // 유효성 검사
  if (!email.value) {
    emailError.value = '이메일을 입력해주세요.'
    return
  }
  if (!password.value) {
    passwordError.value = '비밀번호를 입력해주세요.'
    return
  }
  
  isLoading.value = true
  
  try {
    await authStore.login(email.value, password.value)
    router.push('/')
  } catch (err) {
    console.error('로그인 에러:', err)
    if (err.response?.status === 400) {
      passwordError.value = '이메일 또는 비밀번호가 올바르지 않습니다.'
    } else {
      passwordError.value = '로그인 중 오류가 발생했습니다. 다시 시도해주세요.'
    }
  } finally {
    isLoading.value = false
  }
}

async function handleGoogleCallback(response) {
  if (response.error) {
    console.error('구글 로그인 에러:', response.error)
    passwordError.value = '구글 로그인 중 오류가 발생했습니다. 다시 시도해주세요.'
    return
  }

  isLoading.value = true
  
  try {
    // Google OAuth 토큰을 백엔드로 전송
    await authStore.loginWithGoogle(response.access_token)
    router.push('/')
  } catch (err) {
    console.error('구글 로그인 처리 에러:', err)
    if (err.response?.status === 400) {
      passwordError.value = '구글 로그인 처리 중 오류가 발생했습니다.'
    } else {
      passwordError.value = '로그인 처리 중 오류가 발생했습니다. 다시 시도해주세요.'
    }
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2rem;
  position: relative;
  overflow: hidden;
}

.login-card {
  width: 100%;
  max-width: 450px;
  padding: 3rem;
  position: relative;
  z-index: 2;
}

.login-header {
  text-align: center;
  margin-bottom: 2.5rem;
}

.login-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  display: block;
  filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.1));
}

.login-header h1 {
  font-size: 2.2rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 0.5rem;
  background: linear-gradient(135deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.login-subtitle {
  color: #4a5568;
  font-size: 1rem;
  margin: 0;
}

.login-form {
  margin-bottom: 2rem;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #2d3748;
  font-weight: 600;
  font-size: 0.95rem;
}

.password-input-group {
  position: relative;
}

.password-toggle {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1.2rem;
  color: #666;
  transition: color 0.3s ease;
}

.password-toggle:hover {
  color: #667eea;
}

.form-input.error {
  border-color: #e53e3e;
  box-shadow: 0 0 0 3px rgba(229, 62, 62, 0.1);
}

.error-message {
  color: #e53e3e;
  font-size: 0.85rem;
  margin-top: 0.5rem;
  display: block;
}

.login-btn {
  width: 100%;
  padding: 1rem;
  font-size: 1.1rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
}

.login-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.login-divider {
  text-align: center;
  margin: 2rem 0;
  position: relative;
}

.login-divider::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 0;
  right: 0;
  height: 1px;
  background: #e2e8f0;
  z-index: 1;
}

.login-divider span {
  background: rgba(255, 255, 255, 0.95);
  padding: 0 1rem;
  color: #666;
  font-size: 0.9rem;
  position: relative;
  z-index: 2;
}

.social-login {
  margin-bottom: 2rem;
}

.btn-google {
  width: 100%;
  background: white;
  color: #333;
  border: 2px solid #e2e8f0;
  padding: 1rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  transition: all 0.3s ease;
}

.btn-google:hover {
  border-color: #667eea;
  background: #f8f9fa;
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.google-icon {
  width: 20px;
  height: 20px;
}

.google-setup-notice {
  text-align: center;
  padding: 1rem;
  background: rgba(255, 193, 7, 0.1);
  border: 1px solid rgba(255, 193, 7, 0.3);
  border-radius: 10px;
  margin-bottom: 2rem;
}

.google-setup-notice p {
  color: #856404;
  margin: 0;
  font-size: 0.9rem;
}

.login-footer {
  text-align: center;
  padding-top: 1.5rem;
  border-top: 1px solid #e2e8f0;
}

.login-footer p {
  color: #4a5568;
  margin-bottom: 1rem;
}

.register-link {
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  transition: all 0.3s ease;
  display: inline-block;
}

.register-link:hover {
  background: rgba(102, 126, 234, 0.1);
  transform: translateY(-1px);
}

/* 배경 장식 */
.bg-decoration {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 1;
}

.floating-book {
  position: absolute;
  font-size: 2rem;
  opacity: 0.1;
  animation: float 8s ease-in-out infinite;
}

.floating-book:nth-child(1) {
  top: 20%;
  left: 10%;
  animation-delay: 0s;
}

.floating-book:nth-child(2) {
  top: 60%;
  right: 15%;
  animation-delay: 2s;
}

.floating-book:nth-child(3) {
  bottom: 20%;
  left: 20%;
  animation-delay: 4s;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-20px);
  }
}

@media (max-width: 768px) {
  .login-container {
    padding: 1rem;
  }
  
  .login-card {
    padding: 2rem;
  }
  
  .login-header h1 {
    font-size: 1.8rem;
  }
  
  .login-icon {
    font-size: 3rem;
  }
}
</style>
