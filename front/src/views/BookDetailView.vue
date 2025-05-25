<template>
  <div v-if="targetBook && targetBook.author">
    <h3>{{ targetBook.title }}</h3>
    <button @click="goToCreateThread">📢 쓰레드 작성</button>
    <!-- <button @click="goToThread(targetBook.id)">Thread 작성 룰루랄라</button> -->
    <br><br>
    <img :src="targetBook.cover" style="width: 200px;" />
    <p>{{ targetBook.description }}</p>
    <p><b>출판사:</b> {{ targetBook.publisher }}</p>
    <p><b>출판일:</b> {{ targetBook.pub_date }}</p>
    <p><b>ISBN:</b> {{ targetBook.isbn }}</p>
    <p><b>고객 리뷰 평점:</b> {{ targetBook.customer_review_rank }}</p>

    <h3>작가 정보</h3>
    <h4>{{ targetBook.author.name }}</h4>
    <img :src="targetBook.author.photo" alt="작가 사진" />
    <p><b>작가 소개: </b>{{ targetBook.author.info }}</p>
    
  </div>
  <div v-else>
    로딩 중...
  </div>
</template>

<script setup>
  import { ref, onMounted } from 'vue'
  import { useRoute, useRouter } from 'vue-router';
  import { useBooksStore } from '@/stores/booksList';
  import { useAuthStore } from '@/stores/auth'

  const route = useRoute()
  const router = useRouter()
  const store = useBooksStore()
  const authStore = useAuthStore()

  const targetBook = ref(null)
  const bookId = route.params.bookId

  onMounted(async () => {
  targetBook.value = await store.getBookById(bookId)
  })
  console.log(targetBook)

  const goToCreateThread = () => {
  if (!authStore.isAuthenticated) {
    alert('로그인해야 쓰레드를 작성할 수 있습니다.')
    return
  }
    router.push({ name: 'threadCreate', query: { bookId: bookId } })
  }

  // const goToThread = (pk) => {
  //   router.push({name: 'threadWrite', params: {'bookId':pk}})
  // }

</script>

<style scoped>

</style>