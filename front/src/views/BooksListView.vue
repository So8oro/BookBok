<template>
  <div class="books-container">
    <div class="books-header">
      <h1>📚 도서 목록</h1>
      <p class="books-subtitle">북복에서 다양한 책들을 만나보세요!</p>
    </div>
    
    <!-- 검색 섹션 -->
    <div class="search-section card">
      <div class="search-controls">
        <div class="search-type-selector">
          <label for="searchType">검색 범위:</label>
          <select id="searchType" v-model="searchType" class="form-select">
            <option value="all">전체</option>
            <option value="title">제목</option>
            <option value="author">작가</option>
            <option value="description">설명</option>
          </select>
        </div>
        
        <div class="search-input-group">
          <input 
            type="text" 
            v-model="searchQuery" 
            @input="handleSearch"
            placeholder="검색어를 입력하세요..."
            class="form-input search-input"
          />
          <button @click="clearSearch" class="btn-clear" v-if="searchQuery">
            ✕
          </button>
        </div>
      </div>
    </div>

    <BookList 
      :search-type="searchType" 
      :search-query="searchQuery" 
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import BookList from '@/components/BookList.vue'

const route = useRoute()
const searchType = ref('all')
const searchQuery = ref('')

onMounted(() => {
  // URL 쿼리 파라미터에서 검색 조건 가져오기
  if (route.query.search_type) {
    searchType.value = route.query.search_type
  }
  if (route.query.search_query) {
    searchQuery.value = route.query.search_query
  }
})

const handleSearch = () => {
  // 검색은 BookList 컴포넌트에서 처리
}

const clearSearch = () => {
  searchQuery.value = ''
}
</script>

<style scoped>
.books-container {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.books-header {
  text-align: center;
  margin-bottom: 3rem;
}

.books-subtitle {
  color: white !important;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.5);
  background: rgba(255, 255, 255, 0.1);
  padding: 0.5rem 1rem;
  border-radius: 25px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  display: inline-block;
  margin-top: 1rem;
  font-size: 1.2rem;
}

.search-section {
  margin-bottom: 2rem;
}

.search-controls {
  display: flex;
  gap: 1.5rem;
  align-items: end;
  flex-wrap: wrap;
}

.search-type-selector {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  min-width: 120px;
}

.search-type-selector label {
  font-weight: 500;
  color: #4a5568;
  font-size: 0.9rem;
}

.form-select {
  padding: 0.75rem;
  border: 2px solid #e2e8f0;
  border-radius: 10px;
  font-size: 1rem;
  background: rgba(255, 255, 255, 0.9);
  transition: all 0.3s ease;
}

.form-select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.search-input-group {
  flex: 1;
  position: relative;
  min-width: 300px;
}

.search-input {
  padding-right: 3rem;
}

.btn-clear {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: #999;
  cursor: pointer;
  font-size: 1.2rem;
  padding: 0.25rem;
  border-radius: 50%;
  transition: all 0.3s ease;
}

.btn-clear:hover {
  background-color: #f7fafc;
  color: #667eea;
}

@media (max-width: 768px) {
  .search-controls {
    flex-direction: column;
    align-items: stretch;
  }
  
  .search-input-group {
    min-width: auto;
  }
  
  .books-container {
    padding: 1rem;
  }
}
</style>