<template>
  <div>
    <h1>BooksListView</h1>
    <BookList/>
    <!-- <BookList
      v-for="book in store.books"
      :key="book.pk"
      :book = "book"
    /> -->
  </div>
</template>

<script setup>
import BookList from '@/components/BookList.vue';

  // import BookList from '@/components/BookList.vue'
  // import { useBooksStore } from '@/stores/booksList'
  // const store = useBooksStore()

</script>

<style scoped>

</style>