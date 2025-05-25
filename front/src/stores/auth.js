// src/stores/auth.js
import { defineStore } from 'pinia'
import { loginUser } from '@/api/auth'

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
    logout() {
      this.accessToken = null
      this.refreshToken = null
      this.user = null
      this.isAuthenticated = false

      localStorage.removeItem('access')
      localStorage.removeItem('refresh')
      localStorage.removeItem('user')
    },
  },
})
