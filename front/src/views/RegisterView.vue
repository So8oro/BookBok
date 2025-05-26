<template>
  <div class="register-container">
    <div class="register-card card">
      <div class="register-header">
        <div class="register-icon">🚀</div>
        <h1>북복 회원가입</h1>
        <p class="register-subtitle">책과 함께하는 새로운 여행을 시작하세요</p>
      </div>

      <form @submit.prevent="handleRegister" class="register-form">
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
          <label for="nickname">👤 닉네임</label>
          <input 
            id="nickname"
            v-model="nickname" 
            type="text" 
            placeholder="북복에서 사용할 닉네임" 
            required 
            class="form-input"
            :class="{ 'error': nicknameError }"
            maxlength="15"
          />
          <span v-if="nicknameError" class="error-message">{{ nicknameError }}</span>
          <span v-else class="help-text">2-15자의 한글, 영문, 숫자를 사용할 수 있습니다</span>
        </div>

        <div class="form-group">
          <label for="password">🔒 비밀번호</label>
          <div class="password-input-group">
            <input 
              id="password"
              v-model="password" 
              :type="showPassword ? 'text' : 'password'" 
              placeholder="안전한 비밀번호를 입력하세요" 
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
          <span v-else class="help-text">8자 이상, 영문, 숫자, 특수문자를 포함해주세요</span>
        </div>

        <div class="form-group">
          <label for="password2">🔒 비밀번호 확인</label>
          <div class="password-input-group">
            <input 
              id="password2"
              v-model="password2" 
              :type="showPassword2 ? 'text' : 'password'" 
              placeholder="비밀번호를 다시 입력하세요" 
              required 
              class="form-input"
              :class="{ 'error': password2Error, 'success': password2 && !password2Error }"
            />
            <button 
              type="button" 
              @click="showPassword2 = !showPassword2" 
              class="password-toggle"
            >
              {{ showPassword2 ? '🙈' : '👁️' }}
            </button>
          </div>
          <span v-if="password2Error" class="error-message">{{ password2Error }}</span>
          <span v-else-if="password2 && !password2Error" class="success-message">✅ 비밀번호가 일치합니다</span>
        </div>

        <div class="terms-group">
          <label class="checkbox-label">
            <input 
              type="checkbox" 
              v-model="agreeToTerms" 
              class="checkbox-input"
            >
            <span class="checkbox-custom"></span>
            <span class="checkbox-text">
              <a href="#" class="terms-link">이용약관</a> 및 
              <a href="#" class="terms-link">개인정보처리방침</a>에 동의합니다
            </span>
          </label>
          <span v-if="termsError" class="error-message">{{ termsError }}</span>
        </div>

        <button 
          type="submit" 
          class="btn btn-primary register-btn" 
          :disabled="isLoading || !isFormValid"
        >
          <span v-if="isLoading">가입 처리 중...</span>
          <span v-else>🎉 회원가입 완료</span>
        </button>
      </form>

      <div class="register-divider" v-if="isGoogleLoginEnabled">
        <span>또는</span>
      </div>

      <div class="social-login" v-if="isGoogleLoginEnabled">
        <GoogleLogin 
          :callback="handleGoogleCallback"
          class="btn btn-google"
        >
          <template #default>
            <img src="https://developers.google.com/identity/images/g-logo.png" alt="Google" class="google-icon">
            구글로 시작하기
          </template>
        </GoogleLogin>
      </div>

      <div v-else class="google-setup-notice">
        <p>💡 구글 로그인을 사용하려면 관리자에게 문의하세요.</p>
      </div>

      <div class="register-footer">
        <p>이미 북복 회원이신가요?</p>
        <RouterLink :to="{ name: 'login' }" class="login-link">
          📚 로그인하기
        </RouterLink>
      </div>
    </div>

    <!-- 배경 장식 -->
    <div class="bg-decoration">
      <div class="floating-star">⭐</div>
      <div class="floating-star">✨</div>
      <div class="floating-star">💫</div>
      <div class="floating-star">🌟</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { useRouter } from 'vue-router'
import { registerUser } from '@/api/auth'
import { useAuthStore } from '@/stores/auth'
import { GoogleLogin } from 'vue3-google-login'

const email = ref('')
const nickname = ref('')
const password = ref('')
const password2 = ref('')
const showPassword = ref(false)
const showPassword2 = ref(false)
const agreeToTerms = ref(false)
const isLoading = ref(false)

// 에러 상태
const emailError = ref('')
const nicknameError = ref('')
const passwordError = ref('')
const password2Error = ref('')
const termsError = ref('')

const router = useRouter()
const authStore = useAuthStore()

// Google OAuth 설정 확인
const isGoogleLoginEnabled = computed(() => {
  const clientId = import.meta.env.VITE_GOOGLE_CLIENT_ID
  return clientId && clientId !== '여기에_실제_구글_클라이언트_ID_입력'
})

// 실시간 유효성 검사
watch(email, (newEmail) => {
  if (newEmail && !isValidEmail(newEmail)) {
    emailError.value = '올바른 이메일 형식이 아닙니다.'
  } else {
    emailError.value = ''
  }
})

watch(nickname, (newNickname) => {
  if (newNickname && (newNickname.length < 2 || newNickname.length > 15)) {
    nicknameError.value = '닉네임은 2-15자여야 합니다.'
  } else {
    nicknameError.value = ''
  }
})

watch(password, (newPassword) => {
  if (newPassword && !isValidPassword(newPassword)) {
    passwordError.value = '8자 이상, 영문, 숫자, 특수문자를 포함해야 합니다.'
  } else {
    passwordError.value = ''
  }
  
  // 비밀번호 확인도 다시 검사
  if (password2.value) {
    checkPasswordConfirm()
  }
})

watch(password2, () => {
  checkPasswordConfirm()
})

// 폼 유효성 검사
const isFormValid = computed(() => {
  return email.value && 
         nickname.value && 
         password.value && 
         password2.value && 
         agreeToTerms.value &&
         !emailError.value && 
         !nicknameError.value && 
         !passwordError.value && 
         !password2Error.value
})

// 유효성 검사 함수들
function isValidEmail(email) {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return emailRegex.test(email)
}

function isValidPassword(password) {
  const passwordRegex = /^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$/
  return passwordRegex.test(password)
}

function checkPasswordConfirm() {
  if (password2.value && password.value !== password2.value) {
    password2Error.value = '비밀번호가 일치하지 않습니다.'
  } else {
    password2Error.value = ''
  }
}

const handleRegister = async () => {
  // 에러 초기화
  emailError.value = ''
  nicknameError.value = ''
  passwordError.value = ''
  password2Error.value = ''
  termsError.value = ''

  // 최종 유효성 검사
  if (!email.value) {
    emailError.value = '이메일을 입력해주세요.'
    return
  }
  if (!isValidEmail(email.value)) {
    emailError.value = '올바른 이메일 형식이 아닙니다.'
    return
  }
  if (!nickname.value) {
    nicknameError.value = '닉네임을 입력해주세요.'
    return
  }
  if (!password.value) {
    passwordError.value = '비밀번호를 입력해주세요.'
    return
  }
  if (!isValidPassword(password.value)) {
    passwordError.value = '8자 이상, 영문, 숫자, 특수문자를 포함해야 합니다.'
    return
  }
  if (password.value !== password2.value) {
    password2Error.value = '비밀번호가 일치하지 않습니다.'
    return
  }
  if (!agreeToTerms.value) {
    termsError.value = '이용약관에 동의해주세요.'
    return
  }

  isLoading.value = true

  try {
    await registerUser({
      email: email.value,
      nickname: nickname.value,
      password: password.value,
      password2: password2.value,
    })
    
    // 성공 알림
    alert('🎉 북복 가입을 환영합니다! 이제 로그인해주세요.')
    router.push('/login')
  } catch (err) {
    console.error('회원가입 에러:', err)
    
    // 서버 에러 처리
    if (err.response?.data) {
      const errorData = err.response.data
      if (errorData.email) {
        emailError.value = errorData.email[0] || '이미 존재하는 이메일입니다.'
      }
      if (errorData.nickname) {
        nicknameError.value = errorData.nickname[0] || '이미 존재하는 닉네임입니다.'
      }
      if (errorData.password) {
        passwordError.value = errorData.password[0] || '비밀번호 형식이 올바르지 않습니다.'
      }
    } else {
      alert('회원가입 중 오류가 발생했습니다. 다시 시도해주세요.')
    }
  } finally {
    isLoading.value = false
  }
}

const handleGoogleCallback = async (response) => {
  if (response.error) {
    console.error('구글 로그인 에러:', response.error)
    alert('구글 로그인 중 오류가 발생했습니다. 다시 시도해주세요.')
    return
  }

  isLoading.value = true
  
  try {
    // Google OAuth 토큰을 사용하여 로그인/회원가입 처리
    await authStore.loginWithGoogle(response.access_token)
    
    // 성공 시 메인 페이지로 이동
    alert('🎉 구글 로그인 성공! 북복에 오신 것을 환영합니다!')
    router.push('/')
  } catch (err) {
    console.error('구글 로그인 처리 에러:', err)
    alert('구글 로그인 처리 중 오류가 발생했습니다. 다시 시도해주세요.')
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.register-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2rem;
  position: relative;
  overflow: hidden;
}

.register-card {
  width: 100%;
  max-width: 500px;
  padding: 3rem;
  position: relative;
  z-index: 2;
}

.register-header {
  text-align: center;
  margin-bottom: 2.5rem;
}

.register-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  display: block;
  filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.1));
}

.register-header h1 {
  font-size: 2.2rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 0.5rem;
  background: linear-gradient(135deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.register-subtitle {
  color: #4a5568;
  font-size: 1rem;
  margin: 0;
}

.register-form {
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

.form-input.success {
  border-color: #38a169;
  box-shadow: 0 0 0 3px rgba(56, 161, 105, 0.1);
}

.error-message {
  color: #e53e3e;
  font-size: 0.85rem;
  margin-top: 0.5rem;
  display: block;
}

.success-message {
  color: #38a169;
  font-size: 0.85rem;
  margin-top: 0.5rem;
  display: block;
}

.help-text {
  color: #666;
  font-size: 0.8rem;
  margin-top: 0.5rem;
  display: block;
}

.terms-group {
  margin: 2rem 0;
  padding: 1.5rem;
  background: rgba(102, 126, 234, 0.05);
  border-radius: 10px;
  border: 1px solid rgba(102, 126, 234, 0.1);
}

.checkbox-label {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  cursor: pointer;
  line-height: 1.5;
}

.checkbox-input {
  display: none;
}

.checkbox-custom {
  width: 20px;
  height: 20px;
  border: 2px solid #e2e8f0;
  border-radius: 4px;
  position: relative;
  transition: all 0.3s ease;
  flex-shrink: 0;
  margin-top: 2px;
}

.checkbox-input:checked + .checkbox-custom {
  background: linear-gradient(135deg, #667eea, #764ba2);
  border-color: #667eea;
}

.checkbox-input:checked + .checkbox-custom::after {
  content: '✓';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: white;
  font-size: 12px;
  font-weight: bold;
}

.checkbox-text {
  color: #4a5568;
  font-size: 0.9rem;
}

.terms-link {
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
}

.terms-link:hover {
  text-decoration: underline;
}

.register-btn {
  width: 100%;
  padding: 1rem;
  font-size: 1.1rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
}

.register-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.register-divider {
  text-align: center;
  margin: 2rem 0;
  position: relative;
}

.register-divider::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 0;
  right: 0;
  height: 1px;
  background: #e2e8f0;
  z-index: 1;
}

.register-divider span {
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

.register-footer {
  text-align: center;
  padding-top: 1.5rem;
  border-top: 1px solid #e2e8f0;
}

.register-footer p {
  color: #4a5568;
  margin-bottom: 1rem;
}

.login-link {
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  transition: all 0.3s ease;
  display: inline-block;
}

.login-link:hover {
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

.floating-star {
  position: absolute;
  font-size: 1.5rem;
  opacity: 0.15;
  animation: twinkle 4s ease-in-out infinite;
}

.floating-star:nth-child(1) {
  top: 15%;
  left: 8%;
  animation-delay: 0s;
}

.floating-star:nth-child(2) {
  top: 25%;
  right: 12%;
  animation-delay: 1s;
}

.floating-star:nth-child(3) {
  bottom: 25%;
  left: 15%;
  animation-delay: 2s;
}

.floating-star:nth-child(4) {
  bottom: 15%;
  right: 8%;
  animation-delay: 3s;
}

@keyframes twinkle {
  0%, 100% {
    opacity: 0.15;
    transform: scale(1);
  }
  50% {
    opacity: 0.3;
    transform: scale(1.2);
  }
}

@media (max-width: 768px) {
  .register-container {
    padding: 1rem;
  }
  
  .register-card {
    padding: 2rem;
  }
  
  .register-header h1 {
    font-size: 1.8rem;
  }
  
  .register-icon {
    font-size: 3rem;
  }
  
  .terms-group {
    padding: 1rem;
  }
  
  .checkbox-label {
    gap: 0.5rem;
  }
}
</style>
