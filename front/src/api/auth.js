// src/api/auth.js
import api from './axios' // ← 설정된 axios 인스턴스 사용

// 회원가입
export async function registerUser(payload) {
  const res = await api.post('/accounts/register/', payload)
  return res.data
}

// 로그인
export async function loginUser({ email, password }) {
  const res = await api.post('/token/', { email, password })
  return res.data  // { access, refresh }
}

// 구글 소셜 로그인
export async function googleLogin(googleToken) {
  const res = await api.post('/accounts/google/', { 
    access_token: googleToken 
  })
  return res.data  // { access, refresh, user }
}

