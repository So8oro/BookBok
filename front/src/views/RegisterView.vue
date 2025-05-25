<template>
  <form @submit.prevent="handleRegister">
    <input v-model="email" type="email" placeholder="이메일" required />
    <input v-model="nickname" type="text" placeholder="닉네임" required />
    <input v-model="password" type="password" placeholder="비밀번호" required />
    <input v-model="password2" type="password" placeholder="비밀번호 확인" required />
    <button type="submit">회원가입</button>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { registerUser } from '@/api/auth'

const email = ref('')
const nickname = ref('')
const password = ref('')
const password2 = ref('')
const router = useRouter()

const handleRegister = async () => {
  try {
    await registerUser({
      email: email.value,
      nickname: nickname.value,
      password: password.value,
      password2: password2.value,
    })
    alert('회원가입이 완료되었습니다!')
    router.push('/login')
  } catch (err) {
    alert('회원가입 실패: ' + JSON.stringify(err.response?.data || err.message))
  }
}
</script>
