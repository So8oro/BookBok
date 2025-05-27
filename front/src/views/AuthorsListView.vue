<template>
  <div class="authors-container">
    <div class="authors-header">
      <h1>👨‍💼 작가 목록</h1>
      <p class="authors-subtitle">북복에서 다양한 작가들을 만나보세요!</p>
    </div>
    
    <!-- 검색 섹션 -->
    <div class="search-section card">
      <div class="search-controls">
        <div class="search-input-group">
          <input 
            type="text" 
            v-model="searchQuery" 
            @input="handleSearch"
            placeholder="작가 이름을 검색하세요..."
            class="form-input search-input"
          />
          <button @click="clearSearch" class="btn-clear" v-if="searchQuery">
            ✕
          </button>
        </div>
      </div>
      
      <div class="search-tips">
        <p>💡 <strong>검색 팁:</strong> 작가의 이름 일부만 입력해도 검색이 가능합니다.</p>
      </div>
    </div>

    <AuthorList 
      :search-query="searchQuery" 
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import AuthorList from '@/components/AuthorList.vue'

const searchQuery = ref('')

const handleSearch = () => {
  // 검색은 AuthorList 컴포넌트에서 처리
}

const clearSearch = () => {
  searchQuery.value = ''
}
</script>

<style scoped>
.authors-container {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.authors-header {
  text-align: center;
  margin-bottom: 3rem;
}

.authors-header h1 {
  font-size: 2.5rem;
  color: #2d3748;
  margin-bottom: 1rem;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
}

.authors-subtitle {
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
  justify-content: center;
  margin-bottom: 1rem;
}

.search-input-group {
  position: relative;
  width: 100%;
  max-width: 500px;
}

.search-input {
  width: 100%;
  padding: 1rem 3rem 1rem 1.5rem;
  border: 2px solid #e2e8f0;
  border-radius: 25px;
  font-size: 1.1rem;
  background: rgba(255, 255, 255, 0.9);
  transition: all 0.3s ease;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.search-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1), 0 4px 20px rgba(0, 0, 0, 0.15);
  transform: translateY(-2px);
}

.search-input::placeholder {
  color: #a0aec0;
  font-style: italic;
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
  padding: 0.5rem;
  border-radius: 50%;
  transition: all 0.3s ease;
  width: 2rem;
  height: 2rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-clear:hover {
  background-color: #f7fafc;
  color: #667eea;
  transform: translateY(-50%) scale(1.1);
}

.search-tips {
  text-align: center;
  margin-top: 1rem;
}

.search-tips p {
  color: #4a5568;
  font-size: 0.9rem;
  background: rgba(102, 126, 234, 0.05);
  padding: 0.75rem 1.5rem;
  border-radius: 15px;
  display: inline-block;
  border: 1px solid rgba(102, 126, 234, 0.1);
}

.card {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 20px;
  padding: 2rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.form-input {
  padding: 0.75rem;
  border: 2px solid #e2e8f0;
  border-radius: 10px;
  font-size: 1rem;
  background: rgba(255, 255, 255, 0.9);
  transition: all 0.3s ease;
}

.form-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

@media (max-width: 768px) {
  .authors-container {
    padding: 1rem;
  }
  
  .authors-header h1 {
    font-size: 2rem;
  }
  
  .authors-subtitle {
    font-size: 1rem;
    padding: 0.5rem 0.75rem;
  }
  
  .search-section {
    padding: 1.5rem;
  }
  
  .search-input {
    font-size: 1rem;
    padding: 0.875rem 2.5rem 0.875rem 1.25rem;
  }
  
  .search-tips p {
    font-size: 0.8rem;
    padding: 0.5rem 1rem;
  }
}
</style> 