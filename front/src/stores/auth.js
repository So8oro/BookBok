// src/stores/auth.js
import { defineStore } from 'pinia'
import { loginUser, googleLogin } from '@/api/auth'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    accessToken: localStorage.getItem('access') || null,
    refreshToken: localStorage.getItem('refresh') || null,
    user: JSON.parse(localStorage.getItem('user')) || null,
    isAuthenticated: !!localStorage.getItem('access'),
  }),
  actions: {
    async login(email, password) {
      const data = await loginUser({ email, password })
      this.accessToken = data.access
      this.refreshToken = data.refresh
      this.user = data.user
      this.isAuthenticated = true

      localStorage.setItem('access', data.access)
      localStorage.setItem('refresh', data.refresh)
      localStorage.setItem('user', JSON.stringify(data.user)) // 사용자 정보 저장
    },
    
    async loginWithGoogle(googleToken) {
      const data = await googleLogin(googleToken)
      this.accessToken = data.access
      this.refreshToken = data.refresh
      this.user = data.user
      this.isAuthenticated = true

      localStorage.setItem('access', data.access)
      localStorage.setItem('refresh', data.refresh)
      localStorage.setItem('user', JSON.stringify(data.user))
    },
    
    logout() {
      this.accessToken = null
      this.refreshToken = null
      this.user = null
      this.isAuthenticated = false

      localStorage.removeItem('access')
      localStorage.removeItem('refresh')
      localStorage.removeItem('user')
    },
    updateTokens(accessToken, refreshToken = null) {
      this.accessToken = accessToken
      if (refreshToken) {
        this.refreshToken = refreshToken
      }
      this.isAuthenticated = true
      
      localStorage.setItem('access', accessToken)
      if (refreshToken) {
        localStorage.setItem('refresh', refreshToken)
      }
    },
    checkAuthStatus() {
      const token = localStorage.getItem('access')
      const user = localStorage.getItem('user')
      
      if (token && user) {
        this.accessToken = token
        this.refreshToken = localStorage.getItem('refresh')
        this.user = JSON.parse(user)
        this.isAuthenticated = true
      } else {
        this.logout()
      }
    }
  },
})
