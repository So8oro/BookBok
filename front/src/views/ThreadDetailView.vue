<template>
  <div v-if="thread">
    <h1>{{ thread.title }}</h1>
    <p>작성자: {{ thread.user.nickname }}</p>
    <button
      v-if="authStore.user?.id === thread.user.id"
      @click="deleteThread"
    >
      삭제
    </button>
    <p>{{ thread.content }}</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()
const thread = ref(null)

onMounted(async () => {
  const res = await axios.get(`http://localhost:8000/api/v1/threads/${route.params.threadId}/`)
  thread.value = res.data
})

const deleteThread = async () => {
  const confirmDelete = confirm('정말 삭제하시겠습니까?')
  if (!confirmDelete) return

  try {
    await axios.delete(`http://localhost:8000/api/v1/threads/${route.params.threadId}/delete/`, {
      headers: {
        Authorization: `Bearer ${authStore.accessToken}`
      }
    })
    alert('삭제되었습니다.')
    router.push('/')  // 홈으로 이동
  } catch (err) {
    console.error(err)
    alert('삭제에 실패했습니다.')
  }
}

console.log(authStore.user)
console.log(thread)

</script>


<!-- <template>
  <div>
    <h1>{{ targetThread.title }}</h1>
    <hr>
    <div>
      <h3>{{ targetBook.fields.title }}</h3>
      <img :src="targetBook.fields.cover" alt=""  style="width: 200px; height: auto;" >
      <p><b>작가: </b>{{ targetBook.fields.author }}</p>
      <p><b>출판일: </b>{{ targetBook.fields.pub_date }}</p>
      <p><b>고객 리뷰 평점: </b>{{ targetBook.fields.customer_review_rank }}</p>
    </div>
    <hr>
    <p>{{ targetThread.content }}</p>
  </div>
</template>

<script setup>
  import { useThreadsStore } from '@/stores/threadList';
  import { useBooksStore } from '@/stores/booksList';
  import { useRoute, useRouter } from 'vue-router';

  const threadStore = useThreadsStore()
  const bookStore = useBooksStore()
  const route = useRoute()
  const router = useRouter()

  const threadIdParam = route.params.threadId

  const targetThread = threadStore.getThreadById(threadIdParam)
  const targetBook = bookStore.getBookByPk(targetThread.bookId)


</script>

<style scoped>

</style> -->