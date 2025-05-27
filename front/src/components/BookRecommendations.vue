<template>
  <div class="book-recommendations">
    <div class="recommendations-header">
      <h2 class="section-title">
        <span class="title-icon">🎯</span>
        {{ isAuthenticated ? '맞춤 추천 도서' : '인기 추천 도서' }}
      </h2>
      <p class="section-subtitle">
        {{ isAuthenticated 
          ? '당신의 취향을 바탕으로 선별한 특별한 책들을 만나보세요' 
          : '많은 독자들이 사랑하는 인기 도서들을 확인해보세요' 
        }}
      </p>
    </div>

    <!-- 로딩 상태 -->
    <div v-if="loading" class="loading-container">
      <div class="loading-spinner"></div>
      <p class="loading-text">추천 도서를 찾고 있습니다...</p>
    </div>

    <!-- 오류 상태 -->
    <div v-else-if="error" class="error-container">
      <div class="error-icon">⚠️</div>
      <p class="error-text">{{ error }}</p>
      <button @click="fetchRecommendations" class="retry-btn">
        다시 시도
      </button>
    </div>

    <!-- 추천 도서 목록 -->
    <div v-else-if="recommendations.length > 0" class="recommendations-content">
      <!-- 추천 정보 -->
      <div v-if="recommendationInfo" class="recommendation-info">
        <div class="info-badge" :class="{ 'fallback': recommendationInfo.fallback }">
          <span class="badge-icon">
            {{ recommendationInfo.fallback ? '📚' : (isAuthenticated ? '🎯' : '🔥') }}
          </span>
          <span class="badge-text">
            {{ recommendationInfo.fallback 
              ? '기본 추천' 
              : (isAuthenticated ? 'AI 맞춤 추천' : '인기 추천') 
            }}
          </span>
        </div>
        <span class="recommendation-count">{{ recommendations.length }}권의 도서</span>
      </div>

      <!-- 도서 그리드 -->
      <div class="books-grid">
        <div
          v-for="(book, index) in recommendations"
          :key="book.id"
          class="book-card"
          @click="goToBookDetail(book.id)"
          :style="{ animationDelay: `${index * 0.1}s` }"
        >
          <div class="book-rank">{{ index + 1 }}</div>
          
          <div class="book-cover-container">
            <img 
              :src="book.cover" 
              :alt="book.title" 
              class="book-cover"
              @error="handleImageError"
            />
            <div class="book-overlay">
              <button class="view-detail-btn">
                📖 상세보기
              </button>
            </div>
          </div>

          <div class="book-info">
            <h3 class="book-title">{{ book.title }}</h3>
            <p class="book-author">✍️ {{ book.author.name }}</p>
            <div class="book-rating" v-if="book.customer_review_rank">
              <span class="rating-stars">
                {{ getStarRating(book.customer_review_rank) }}
              </span>
              <span class="rating-number">({{ book.customer_review_rank }}/10)</span>
            </div>
            <p class="book-description">{{ getShortDescription(book.description) }}</p>
          </div>
        </div>
      </div>

      <!-- 더보기 버튼 -->
      <div class="more-books-section">
        <router-link to="/books" class="more-books-btn">
          📚 더 많은 도서 둘러보기
        </router-link>
      </div>
    </div>

    <!-- 추천 도서 없음 -->
    <div v-else class="no-recommendations">
      <div class="no-recommendations-icon">📚</div>
      <h3>추천할 도서가 없습니다</h3>
      <p>{{ isAuthenticated 
        ? '책에 태그를 평가하시면 더 정확한 추천을 받을 수 있습니다.' 
        : '로그인하시면 맞춤 추천을 받을 수 있습니다.' 
      }}</p>
      <div class="action-buttons">
        <router-link v-if="!isAuthenticated" to="/login" class="action-btn primary">
          로그인하기
        </router-link>
        <router-link to="/books" class="action-btn secondary">
          도서 둘러보기
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/axios'

const router = useRouter()
const authStore = useAuthStore()

const recommendations = ref([])
const loading = ref(false)
const error = ref(null)
const recommendationInfo = ref(null)

const isAuthenticated = computed(() => authStore.isAuthenticated)

const fetchRecommendations = async () => {
  loading.value = true
  error.value = null
  
  try {
    const response = await api.get('/books/recommendations/', {
      params: { count: 8 }
    })
    
    recommendations.value = response.data.recommendations || []
    recommendationInfo.value = {
      count: response.data.count,
      userAuthenticated: response.data.user_authenticated,
      fallback: response.data.fallback || false
    }
    
    if (response.data.error) {
      console.warn('추천 시스템 경고:', response.data.error)
    }
    
  } catch (err) {
    console.error('추천 도서 로딩 실패:', err)
    error.value = '추천 도서를 불러오는데 실패했습니다. 잠시 후 다시 시도해주세요.'
  } finally {
    loading.value = false
  }
}

const goToBookDetail = (bookId) => {
  router.push(`/books/${bookId}`)
}

const handleImageError = (event) => {
  event.target.src = '/default-book-cover.png'
}

const getShortDescription = (description) => {
  if (!description) return ''
  return description.length > 80 ? description.substring(0, 80) + '...' : description
}

const getStarRating = (rating) => {
  const stars = Math.round(rating / 2) // 10점 만점을 5점 만점으로 변환
  return '⭐'.repeat(stars) + '☆'.repeat(5 - stars)
}

onMounted(() => {
  fetchRecommendations()
})
</script>

<style scoped>
.book-recommendations {
  max-width: 1200px;
  margin: 0 auto;
  padding: 3rem 2rem;
}

.recommendations-header {
  text-align: center;
  margin-bottom: 3rem;
}

.section-title {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  font-size: 2.5rem;
  font-weight: 700;
  color: white;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
  margin-bottom: 1rem;
}

.title-icon {
  font-size: 2.5rem;
}

.section-subtitle {
  font-size: 1.2rem;
  color: white;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.5);
  background: rgba(255, 255, 255, 0.1);
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  display: inline-block;
  max-width: 600px;
  line-height: 1.5;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem 2rem;
}

.loading-spinner {
  width: 50px;
  height: 50px;
  border: 4px solid rgba(255, 255, 255, 0.3);
  border-top: 4px solid white;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 1rem;
}

.loading-text {
  color: white;
  font-size: 1.1rem;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
}

.error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem 2rem;
  text-align: center;
}

.error-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.error-text {
  color: white;
  font-size: 1.1rem;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
  margin-bottom: 2rem;
  max-width: 400px;
}

.retry-btn {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.retry-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.recommendations-content {
  animation: fadeInUp 0.6s ease-out;
}

.recommendation-info {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 2rem;
  padding: 1rem 1.5rem;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 15px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.info-badge {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background: linear-gradient(135deg, #667eea, #764ba2);
  border-radius: 20px;
  color: white;
  font-weight: 600;
  box-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
}

.info-badge.fallback {
  background: linear-gradient(135deg, #ffa726, #ff7043);
}

.badge-icon {
  font-size: 1.2rem;
}

.recommendation-count {
  color: white;
  font-weight: 500;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
}

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
}

.book-card {
  position: relative;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  animation: fadeInUp 0.6s ease-out both;
}

.book-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
}

.book-rank {
  position: absolute;
  top: 1rem;
  left: 1rem;
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.9rem;
  z-index: 2;
  box-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
}

.book-cover-container {
  position: relative;
  width: 100%;
  height: 300px;
  overflow: hidden;
}

.book-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.book-card:hover .book-cover {
  transform: scale(1.05);
}

.book-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.book-card:hover .book-overlay {
  opacity: 1;
}

.view-detail-btn {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transform: translateY(20px);
  transition: transform 0.3s ease;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.book-card:hover .view-detail-btn {
  transform: translateY(0);
}

.book-info {
  padding: 1.5rem;
}

.book-title {
  font-size: 1.2rem;
  font-weight: 700;
  color: #2d3748;
  margin: 0 0 0.75rem 0;
  line-height: 1.3;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.book-author {
  color: #667eea;
  font-weight: 600;
  margin: 0 0 0.75rem 0;
  font-size: 1rem;
}

.book-rating {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}

.rating-stars {
  font-size: 1rem;
  line-height: 1;
}

.rating-number {
  color: #666;
  font-size: 0.9rem;
  font-weight: 500;
}

.book-description {
  color: #4a5568;
  font-size: 0.9rem;
  line-height: 1.5;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.more-books-section {
  text-align: center;
}

.more-books-btn {
  display: inline-block;
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  text-decoration: none;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: 600;
  font-size: 1.1rem;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.more-books-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.no-recommendations {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem 2rem;
  text-align: center;
}

.no-recommendations-icon {
  font-size: 5rem;
  margin-bottom: 2rem;
  opacity: 0.6;
}

.no-recommendations h3 {
  color: white;
  font-size: 1.8rem;
  margin-bottom: 1rem;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
}

.no-recommendations p {
  color: white;
  font-size: 1.1rem;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
  margin-bottom: 2rem;
  max-width: 500px;
  line-height: 1.6;
}

.action-buttons {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
  justify-content: center;
}

.action-btn {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
}

.action-btn.primary {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.action-btn.secondary {
  background: rgba(255, 255, 255, 0.2);
  color: white;
  border: 2px solid rgba(255, 255, 255, 0.3);
  backdrop-filter: blur(10px);
}

.action-btn:hover {
  transform: translateY(-2px);
}

.action-btn.primary:hover {
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.action-btn.secondary:hover {
  background: rgba(255, 255, 255, 0.3);
  border-color: rgba(255, 255, 255, 0.5);
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .book-recommendations {
    padding: 2rem 1rem;
  }
  
  .section-title {
    font-size: 2rem;
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .section-subtitle {
    font-size: 1rem;
    padding: 0.5rem 1rem;
  }
  
  .books-grid {
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 1.5rem;
  }
  
  .book-cover-container {
    height: 250px;
  }
  
  .book-info {
    padding: 1rem;
  }
  
  .recommendation-info {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
  
  .action-buttons {
    flex-direction: column;
    align-items: center;
  }
  
  .action-btn {
    width: 200px;
    text-align: center;
  }
}

@media (max-width: 480px) {
  .books-grid {
    grid-template-columns: 1fr;
  }
}
</style> 