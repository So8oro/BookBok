<template>
  <div class="book-list-container">
    <!-- 카테고리 필터 -->
    <div class="category-section card">
      <h3>📂 카테고리</h3>
      <div class="category-list">
        <button 
          @click="selectCategory(0)"
          :class="['category-btn', { active: selectedCategory === 0 }]"
        >
          전체
        </button>
        <button
          v-for="category in categoryStore.categories"
          :key="category.id"
          @click="selectCategory(category.id)"
          :class="['category-btn', { active: selectedCategory === category.id }]"
        >
          {{ category.name }}
        </button>
      </div>
    </div>

    <!-- 검색 결과 정보 -->
    <div v-if="searchQuery" class="search-info">
      <p>
        "<strong>{{ searchQuery }}</strong>" 
        <span v-if="searchType !== 'all'">
          ({{ getSearchTypeLabel(searchType) }})
        </span>
        검색 결과: {{ bookStore.books.length }}권
      </p>
    </div>

    <!-- 도서 목록 -->
    <div v-if="bookStore.books.length > 0" class="books-grid">
      <BookListItem
        v-for="book in bookStore.books"
        :key="book.id"
        :book="book"
      />
    </div>
    
    <!-- 검색 결과 없음 -->
    <div v-else-if="searchQuery" class="no-results">
      <div class="no-results-content">
        <div class="no-results-icon">📚</div>
        <h3>검색 결과가 없습니다</h3>
        <p>"{{ searchQuery }}"에 대한 검색 결과를 찾을 수 없습니다.</p>
        <p>다른 검색어를 시도해보세요.</p>
      </div>
    </div>
    
    <!-- 로딩 상태 -->
    <div v-else-if="isLoading" class="loading">
      도서 목록을 불러오는 중...
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import BookListItem from './BookListItem.vue'
import { useBooksStore } from '@/stores/booksList'
import { useCategoriesStore } from '@/stores/categories'

const props = defineProps({
  searchType: {
    type: String,
    default: 'all'
  },
  searchQuery: {
    type: String,
    default: ''
  }
})

const bookStore = useBooksStore()
const categoryStore = useCategoriesStore()

const selectedCategory = ref(0)
const isLoading = ref(false)

onMounted(() => {
  categoryStore.fetchCategories()
  fetchBooks()
})

// 검색어나 검색 타입이 변경될 때마다 검색 실행
watch([() => props.searchQuery, () => props.searchType], () => {
  fetchBooks()
}, { immediate: false })

async function fetchBooks() {
  isLoading.value = true
  try {
    const params = {}
    
    // 카테고리 필터
    if (selectedCategory.value !== 0) {
      params.category = selectedCategory.value
    }
    
    // 검색 필터
    if (props.searchQuery.trim()) {
      params.search_type = props.searchType
      params.search_query = props.searchQuery.trim()
    }
    
    await bookStore.fetchBooks(params)
  } finally {
    isLoading.value = false
  }
}

function selectCategory(categoryId) {
  selectedCategory.value = categoryId
  fetchBooks()
}

function getSearchTypeLabel(type) {
  const labels = {
    title: '제목',
    author: '작가',
    description: '설명',
    all: '전체'
  }
  return labels[type] || '전체'
}
</script>

<style scoped>
.book-list-container {
  space-y: 2rem;
}

.category-section {
  margin-bottom: 2rem;
}

.category-section h3 {
  margin-bottom: 1rem;
  color: #2d3748;
  font-size: 1.2rem;
}

.category-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
}

.category-btn {
  padding: 0.5rem 1.25rem;
  border: 2px solid #e2e8f0;
  border-radius: 25px;
  background: rgba(255, 255, 255, 0.9);
  color: #4a5568;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
}

.category-btn:hover {
  border-color: #667eea;
  color: #667eea;
  transform: translateY(-1px);
}

.category-btn.active {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  border-color: transparent;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.search-info {
  background: rgba(102, 126, 234, 0.1);
  padding: 1rem;
  border-radius: 10px;
  margin-bottom: 2rem;
  color: #4a5568;
  font-weight: 500;
}

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.no-results {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 300px;
  margin: 2rem 0;
}

.no-results-content {
  text-align: center;
  padding: 2rem;
  background: rgba(255, 255, 255, 0.9);
  border-radius: 15px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.no-results-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  opacity: 0.5;
}

.no-results-content h3 {
  color: #4a5568;
  margin-bottom: 1rem;
}

.no-results-content p {
  color: #666;
  margin: 0.5rem 0;
}

@media (max-width: 768px) {
  .books-grid {
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 1.5rem;
  }
  
  .category-list {
    gap: 0.5rem;
  }
  
  .category-btn {
    padding: 0.4rem 1rem;
    font-size: 0.9rem;
  }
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