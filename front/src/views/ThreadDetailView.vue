<template>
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

</style>