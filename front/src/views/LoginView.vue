<!-- src/views/LoginView.vue -->
<template>
  <form @submit.prevent="handleLogin">
    <input v-model="email" type="email" placeholder="이메일" required />
    <input v-model="password" type="password" placeholder="비밀번호" required />
    <button type="submit">로그인</button>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const authStore = useAuthStore()
const router = useRouter()

async function handleLogin() {
  try {
    await authStore.login(email.value, password.value)
    router.push('/') // 로그인 후 홈으로 이동
  } catch (err) {
    alert('로그인 실패: 이메일 또는 비밀번호 확인')
  }
}
</script>
