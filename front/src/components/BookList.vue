<template>
  <div>
    <li
      v-for="category in categoryStore.categories" :key = 'category.pk' :category="category"
      @click="selectedCategory = category.pk"
    >
      {{ category.fields.name }} 
    </li>
    
    
    <BookListItem 
    v-for="book in filteredBooks"
    :key="book.pk"
    :book = "book"

    
    />


  </div>
</template>

<script setup>
  import {computed, ref} from 'vue'
  import BookListItem from './BookListItem.vue';
  import { useBooksStore } from '@/stores/booksList'
  import { useCategoriesStore } from '@/stores/categories';
  const categoryStore = useCategoriesStore()
  const bookStore = useBooksStore()

  const selectedCategory = ref(0)

  const filteredBooks = computed(() => {
  if (!selectedCategory.value) return bookStore.books
  return bookStore.books.filter(
    book => book.fields.category === selectedCategory.value
  )
  }
)
</script>

<style scoped>

</style>