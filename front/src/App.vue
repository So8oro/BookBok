<template>
<div>
  <nav>
    <RouterLink :to="{name: 'main'}">홈</RouterLink> | 
    <RouterLink :to="{name: 'threads'}">쓰레드</RouterLink> | 
    <RouterLink :to="{name: 'books'}">도서 목록</RouterLink> | 
    <RouterLink :to="{name: 'login'}">로그인</RouterLink> | 
    <RouterLink :to="{name: 'register'}">회원가입</RouterLink> | 
    <button @click="logout">로그아웃</button>

  </nav>
  <div v-if="auth.isAuthenticated">
    {{ auth.user.nickname }}님 환영합니다!
  </div>
  <div v-else>
    로그인 해주세요
  </div>
</div>

<RouterView/>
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

<style scoped>

</style>