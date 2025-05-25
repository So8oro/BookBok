<template>
  <div>
    <h1>📢 쓰레드 작성</h1>
    <input v-model="title" placeholder="제목" />
    <textarea v-model="content" placeholder="내용"></textarea>
    <button @click="createThread">등록</button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const title = ref('')
const content = ref('')
const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const createThread = async () => {
  try {
    const bookId = route.query.bookId
    const res = await axios.post('http://localhost:8000/api/v1/threads/create/', {
      title: title.value,
      content: content.value,
      book: bookId,
    }, {
      headers: {
        Authorization: `Bearer ${authStore.accessToken}`
      }
    })
    const threadId = res.data.id
    console.log(res.data)
    router.push({ name: 'thread', params: { threadId: threadId } })
    console.log('route.params:', route.params)
  } catch (err) {
    console.error(err)
    alert('생성 실패')
  }
}
</script>
