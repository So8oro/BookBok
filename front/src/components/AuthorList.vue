<template>
  <div class="author-list-container">
    <!-- 검색 결과 정보 -->
    <div v-if="searchQuery" class="search-info">
      <p>
        "<strong>{{ searchQuery }}</strong>" 검색 결과: {{ authorStore.authors.length }}명의 작가
      </p>
    </div>

    <!-- 작가 목록 -->
    <div v-if="authorStore.authors.length > 0" class="authors-grid">
      <AuthorListItem
        v-for="author in authorStore.authors"
        :key="author.id"
        :author="author"
      />
    </div>
    
    <!-- 검색 결과 없음 -->
    <div v-else-if="searchQuery" class="no-results">
      <div class="no-results-content">
        <div class="no-results-icon">👨‍💼</div>
        <h3>검색 결과가 없습니다</h3>
        <p>"{{ searchQuery }}"에 대한 검색 결과를 찾을 수 없습니다.</p>
        <p>다른 검색어를 시도해보세요.</p>
      </div>
    </div>
    
    <!-- 로딩 상태 -->
    <div v-else-if="isLoading" class="loading">
      <div class="loading-content">
        <div class="loading-spinner"></div>
        <p>작가 목록을 불러오는 중...</p>
      </div>
    </div>

    <!-- 초기 상태 (검색어 없음) -->
    <div v-else class="initial-state">
      <div class="initial-content">
        <div class="initial-icon">🔍</div>
        <h3>작가를 검색해보세요</h3>
        <p>위의 검색창에서 원하는 작가를 찾아보세요.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import AuthorListItem from './AuthorListItem.vue'
import { useAuthorsStore } from '@/stores/authorsList'

const props = defineProps({
  searchQuery: {
    type: String,
    default: ''
  }
})

const authorStore = useAuthorsStore()
const isLoading = ref(false)

onMounted(() => {
  if (props.searchQuery) {
    fetchAuthors()
  }
})

// 검색어가 변경될 때마다 검색 실행
watch(() => props.searchQuery, (newQuery) => {
  if (newQuery.trim()) {
    fetchAuthors()
  } else {
    authorStore.authors = []
  }
}, { immediate: false })

async function fetchAuthors() {
  if (!props.searchQuery.trim()) {
    authorStore.authors = []
    return
  }

  isLoading.value = true
  try {
    const params = {
      search_query: props.searchQuery.trim()
    }
    
    await authorStore.fetchAuthors(params)
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.author-list-container {
  margin-top: 2rem;
}

.search-info {
  background: rgba(102, 126, 234, 0.1);
  padding: 1rem;
  border-radius: 10px;
  margin-bottom: 2rem;
  color: #4a5568;
  font-weight: 500;
}

.authors-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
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
  background: rgba(255, 255, 255, 0.9);
  padding: 3rem;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
}

.no-results-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.no-results-content h3 {
  color: #2d3748;
  margin-bottom: 1rem;
  font-size: 1.5rem;
}

.no-results-content p {
  color: #4a5568;
  line-height: 1.6;
  margin-bottom: 0.5rem;
}

.loading {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 300px;
  margin: 2rem 0;
}

.loading-content {
  text-align: center;
  background: rgba(255, 255, 255, 0.9);
  padding: 3rem;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #e2e8f0;
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 1rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-content p {
  color: #4a5568;
  font-weight: 500;
}

.initial-state {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 400px;
  margin: 2rem 0;
}

.initial-content {
  text-align: center;
  background: rgba(255, 255, 255, 0.9);
  padding: 4rem;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
}

.initial-icon {
  font-size: 5rem;
  margin-bottom: 1.5rem;
  opacity: 0.7;
}

.initial-content h3 {
  color: #2d3748;
  margin-bottom: 1rem;
  font-size: 1.8rem;
}

.initial-content p {
  color: #4a5568;
  line-height: 1.6;
  font-size: 1.1rem;
}

@media (max-width: 768px) {
  .authors-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .no-results-content,
  .loading-content,
  .initial-content {
    padding: 2rem;
    margin: 1rem;
  }
  
  .initial-icon {
    font-size: 4rem;
  }
  
  .initial-content h3 {
    font-size: 1.5rem;
  }
  
  .initial-content p {
    font-size: 1rem;
  }
}
</style> 