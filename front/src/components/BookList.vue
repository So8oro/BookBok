<template>
  <div>
    <!-- 카테고리 목록 출력 -->
    <ul>
      <li 
        @click="selectCategory(0)"
        :class="{ active: selectedCategory === 0 }"
      >
        전체
      </li>
      <li
        v-for="category in categoryStore.categories"
        :key="category.id"
        @click="selectCategory(category.id)"
        :class="{ active: selectedCategory === category.id }"
      >
        {{ category.name }}
      </li>
    </ul>

    <!-- 도서 리스트 출력 -->
    <BookListItem
      v-for="book in bookStore.books"
      :key="book.id"
      :book="book"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import BookListItem from './BookListItem.vue'
import { useBooksStore } from '@/stores/booksList'
import { useCategoriesStore } from '@/stores/categories'

const bookStore = useBooksStore()
const categoryStore = useCategoriesStore()

const selectedCategory = ref(0)

onMounted(() => {
  categoryStore.fetchCategories()
  bookStore.fetchBooks() // 초기 전체 도서 불러오기
})

function selectCategory(categoryId) {
  selectedCategory.value = categoryId
  bookStore.fetchBooks(categoryId === 0 ? null : categoryId)
}
</script>

<style scoped>
li {
  list-style: none;
  margin-bottom: 0.5rem;
  cursor: pointer;
}
.active {
  font-weight: bold;
  color: royalblue;
}
</style>


<!-- <template>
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

</style> -->