<template>
  <div>
    <h3>{{ targetBook.fields.title }}</h3>
    <button @click="goToThread(targetBook.pk)">Thread 작성 룰루랄라</button>
    <br>
    <br>
    <img :src="targetBook.fields.cover" alt=""  style="width: 200px; height: auto;" >
    <p>{{ targetBook.fields.description }}</p>
    <p><b>출판사: </b>{{ targetBook.fields.publisher }}</p>
    <p><b>출판일: </b>{{ targetBook.fields.pub_date }}</p>
    <p><b>ISBN: </b>{{ targetBook.fields.isbn }}</p>
    <p><b>고객 리뷰 평점: </b>{{ targetBook.fields.customer_review_rank }}</p>

    <h3>작가 정보</h3>
    <h4>{{ targetBook.fields.author }}</h4>
    <img :src="targetBook.fields.author_photo" alt="" style="width: 100px; height: auto;">
    <p>{{ targetBook.fields.author_info }}</p>


  </div>
</template>

<script setup>
  import { useRoute, useRouter } from 'vue-router';
  import { useBooksStore } from '@/stores/booksList';

  const route = useRoute()
  const router = useRouter()
  const store = useBooksStore()

  const bookIdParam = route.params.bookId

  const targetBook = store.getBookByPk(bookIdParam)
  console.log(targetBook)

  const goToThread = (pk) => {
    router.push({name: 'threadWrite', params: {'bookId':pk}})
  }

</script>

<style scoped>

</style>