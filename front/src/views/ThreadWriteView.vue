<template>
  <div>
    <h1>새로운 쓰레드 작성</h1>
    <form @submit.prevent='onAddThread'>
      
      <h3>제목</h3>
      <input type="text" v-model="threadTitle">
      <h3>내용</h3>
      <textarea v-model="threadContent"></textarea>                                         
      <button>제출</button>
      <button @click="goBack">취소</button>
    </form>
    <hr>
    <div>
      <h3>{{ targetBook.fields.title }}</h3>
      <img :src="targetBook.fields.cover" alt=""  style="width: 200px; height: auto;" >
      <p><b>출판사: </b>{{ targetBook.fields.publisher }}</p>
      <p><b>출판일: </b>{{ targetBook.fields.pub_date }}</p>
      <p><b>ISBN: </b>{{ targetBook.fields.isbn }}</p>
      <p><b>고객 리뷰 평점: </b>{{ targetBook.fields.customer_review_rank }}</p>
    </div>
    <hr>
  </div>
</template>

<script setup>
  import { ref } from 'vue'
  import { useRoute, useRouter } from 'vue-router'
  import { useThreadsStore } from '@/stores/threadList'
  import { useBooksStore } from '@/stores/booksList';

  const route = useRoute()
  const router = useRouter()
  const threadStore = useThreadsStore()
  const bookStore = useBooksStore()
  const bookIdParam = route.params.bookId
  
  const threadTitle = ref('')
  const threadContent = ref('')
  
  const onAddThread = function() {
    threadStore.addThread(threadTitle.value, threadContent.value, bookIdParam)
    router.push({name: 'threads'})
  }

  const goBack = (pk) => {
    router.push({name: 'book', params: {'bookId':bookIdParam}})
  }

  const targetBook = bookStore.getBookByPk(bookIdParam)

</script>

<style scoped>

</style>