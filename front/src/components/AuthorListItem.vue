<template>
  <div class="author-card">
    <div class="author-photo-container">
      <img 
        :src="author.author_photo || '/default-author.png'" 
        :alt="author.name"
        class="author-photo"
        @error="handleImageError"
      />
    </div>
    
    <div class="author-info">
      <h3 class="author-name">{{ author.name }}</h3>
      <p class="author-description" v-if="author.author_info">
        {{ truncateText(author.author_info, 150) }}
      </p>
      
      <div class="author-stats">
        <div class="stat-item">
          <span class="stat-icon">📚</span>
          <span class="stat-text">{{ author.book_count || 0 }}권의 도서</span>
        </div>
        <div class="stat-item" v-if="author.avg_rating">
          <span class="stat-icon">⭐</span>
          <span class="stat-text">평점 {{ author.avg_rating.toFixed(1) }}</span>
        </div>
      </div>
      
      <div class="author-actions">
        <button @click="viewAuthorBooks" class="btn-primary">
          작품 보기
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  author: {
    type: Object,
    required: true
  }
})

const router = useRouter()

const truncateText = (text, maxLength) => {
  if (!text) return ''
  return text.length > maxLength ? text.substring(0, maxLength) + '...' : text
}

const handleImageError = (event) => {
  event.target.src = '/default-author.png'
}

const viewAuthorBooks = () => {
  // 해당 작가의 도서 목록으로 이동 (작가 이름으로 검색)
  router.push({
    name: 'books',
    query: { search_type: 'author', search_query: props.author.name }
  })
}
</script>

<style scoped>
.author-card {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  padding: 1.5rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 255, 255, 0.2);
  backdrop-filter: blur(10px);
  display: flex;
  flex-direction: column;
  height: 100%;
}

.author-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
}

.author-photo-container {
  display: flex;
  justify-content: center;
  margin-bottom: 1rem;
}

.author-photo {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid rgba(102, 126, 234, 0.2);
  transition: all 0.3s ease;
}

.author-photo:hover {
  border-color: rgba(102, 126, 234, 0.5);
  transform: scale(1.05);
}

.author-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.author-name {
  font-size: 1.3rem;
  font-weight: bold;
  color: #2d3748;
  margin-bottom: 0.5rem;
  text-align: center;
}

.author-description {
  color: #4a5568;
  line-height: 1.6;
  margin-bottom: 1rem;
  flex: 1;
  font-size: 0.9rem;
}

.author-stats {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  color: #4a5568;
}

.stat-icon {
  font-size: 1rem;
}

.stat-text {
  font-weight: 500;
}

.author-actions {
  display: flex;
  justify-content: center;
  margin-top: auto;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

@media (max-width: 768px) {
  .author-card {
    padding: 1rem;
  }
  
  .author-photo {
    width: 80px;
    height: 80px;
  }
  
  .author-name {
    font-size: 1.1rem;
  }
}
</style> 