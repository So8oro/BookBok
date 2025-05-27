<template>
  <div v-if="targetBook && targetBook.author" class="book-detail-container">
    <!-- 책 정보 섹션 -->
    <div class="book-info-section">
      <div class="book-header">
        <h3>{{ targetBook.title }}</h3>
        <button @click="goToCreateThread" class="create-thread-btn">📢 쓰레드 작성</button>
      </div>
      
      <div class="book-content">
        <img :src="targetBook.cover" class="book-cover" />
        <div class="book-details">
          <p class="book-description">{{ targetBook.description }}</p>
          <div class="book-meta">
            <p><strong>출판사:</strong> {{ targetBook.publisher }}</p>
            <p><strong>출판일:</strong> {{ targetBook.pub_date }}</p>
            <p><strong>ISBN:</strong> {{ targetBook.isbn }}</p>
            <p><strong>고객 리뷰 평점:</strong> {{ targetBook.customer_review_rank }}</p>
          </div>
        </div>
      </div>

      <!-- 작가 정보 -->
      <div class="author-section">
        <h4>작가 정보</h4>
        <div class="author-info">
          <img :src="targetBook.author.photo" alt="author-photo" class="author-photo" />
          <div class="author-details">
            <h5>{{ targetBook.author.name }}</h5>
            <p>{{ targetBook.author.info }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 태그 평가 섹션 -->
    <BookTagRating :book-id="bookId" />

    <!-- 쓰레드 목록 섹션 -->
    <div class="threads-section">
      <h3>📝 이 책에 대한 토론 ({{ targetBook.threads?.length || 0 }})</h3>
      
      <div v-if="targetBook.threads && targetBook.threads.length > 0" class="threads-list">
        <div 
          v-for="thread in targetBook.threads" 
          :key="thread.id" 
          class="thread-item"
          @click="goToThread(thread.id)"
        >
          <div class="thread-header">
            <h4>{{ thread.title }}</h4>
            <span class="thread-date">{{ formatDate(thread.created_at) }}</span>
          </div>
          <p class="thread-preview">{{ getPreview(thread.content) }}</p>
          <div class="thread-meta">
            <span class="thread-author">작성자: {{ thread.user.nickname }}</span>
            <span class="thread-comments">댓글: {{ thread.comments?.length || 0 }}</span>
          </div>
        </div>
      </div>
      
      <div v-else class="no-threads">
        <p>아직 이 책에 대한 토론이 없습니다.</p>
        <p>첫 번째 토론을 시작해보세요!</p>
      </div>
    </div>
  </div>
  <div v-else class="loading">
    로딩 중...
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/axios'
import BookTagRating from '@/components/BookTagRating.vue'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const targetBook = ref(null)
const bookId = route.params.bookId

onMounted(async () => {
  try {
    // 책 상세 정보와 쓰레드 목록을 함께 가져오기
    const res = await api.get(`/books/${bookId}/`)
    targetBook.value = res.data
  } catch (err) {
    console.error('책 정보를 불러오는데 실패했습니다:', err)
  }
})

const goToCreateThread = () => {
  if (!authStore.isAuthenticated) {
    alert('로그인해야 쓰레드를 작성할 수 있습니다.')
    return
  }
  router.push({ name: 'threadCreate', query: { bookId: bookId } })
}

const goToThread = (threadId) => {
  router.push({ name: 'thread', params: { threadId: threadId } })
}

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString('ko-KR')
}

const getPreview = (content) => {
  return content.length > 100 ? content.substring(0, 100) + '...' : content
}

</script>

<style scoped>
.book-detail-container {
  max-width: 1000px;
  margin: 0 auto;
  padding: 2rem;
}

.book-info-section {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  padding: 2.5rem;
  margin-bottom: 2rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.book-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #e2e8f0;
}

.book-header h3 {
  margin: 0;
  color: #2d3748;
  font-size: 2rem;
  font-weight: 700;
  background: linear-gradient(135deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.create-thread-btn {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.create-thread-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.book-content {
  display: flex;
  gap: 2rem;
  margin-bottom: 2rem;
}

.book-cover {
  width: 200px;
  height: auto;
  border-radius: 12px;
  box-shadow: 0 8px 25px rgba(0,0,0,0.15);
  object-fit: contain;
  flex-shrink: 0;
  transition: transform 0.3s ease;
}

.book-cover:hover {
  transform: scale(1.02);
}

.book-details {
  flex: 1;
}

.book-description {
  line-height: 1.7;
  color: #4a5568;
  margin-bottom: 1.5rem;
  font-size: 1.1rem;
}

.book-meta {
  background: rgba(102, 126, 234, 0.05);
  padding: 1.5rem;
  border-radius: 10px;
  border-left: 4px solid #667eea;
}

.book-meta p {
  margin: 0.75rem 0;
  color: #4a5568;
  font-weight: 500;
}

.book-meta strong {
  color: #2d3748;
}

.author-section {
  border-top: 2px solid #e2e8f0;
  padding-top: 2rem;
}

.author-section h4 {
  margin: 0 0 1.5rem 0;
  color: #2d3748;
  font-size: 1.3rem;
  font-weight: 600;
}

.author-info {
  display: flex;
  gap: 1.5rem;
  align-items: flex-start;
  background: rgba(102, 126, 234, 0.05);
  padding: 1.5rem;
  border-radius: 10px;
}

.author-photo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  background-color: #f8f9fa;
  border: 3px solid #667eea;
  flex-shrink: 0;
  transition: transform 0.3s ease;
}

.author-photo:hover {
  transform: scale(1.05);
}

.author-details h5 {
  margin: 0 0 0.75rem 0;
  color: #2d3748;
  font-size: 1.2rem;
  font-weight: 600;
}

.author-details p {
  margin: 0;
  color: #4a5568;
  line-height: 1.6;
}

.threads-section {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  padding: 2.5rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.threads-section h3 {
  margin: 0 0 2rem 0;
  color: #2d3748;
  border-bottom: 2px solid #e2e8f0;
  padding-bottom: 1rem;
  font-size: 1.5rem;
  font-weight: 600;
}

.threads-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.thread-item {
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  padding: 1.5rem;
  cursor: pointer;
  transition: all 0.3s ease;
  background: rgba(255, 255, 255, 0.8);
}

.thread-item:hover {
  border-color: #667eea;
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.15);
  transform: translateY(-2px);
}

.thread-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.thread-header h4 {
  margin: 0;
  color: #2d3748;
  font-size: 1.2rem;
  font-weight: 600;
}

.thread-date {
  color: #666;
  font-size: 0.9rem;
  background: rgba(102, 126, 234, 0.1);
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
}

.thread-preview {
  color: #4a5568;
  line-height: 1.6;
  margin: 1rem 0;
  font-size: 1rem;
}

.thread-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.9rem;
  color: #666;
  font-weight: 500;
}

.thread-author {
  color: #667eea;
}

.thread-comments {
  background: rgba(102, 126, 234, 0.1);
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
}

.no-threads {
  text-align: center;
  padding: 3rem;
  color: #666;
  background: rgba(102, 126, 234, 0.05);
  border-radius: 10px;
}

.no-threads p {
  margin: 0.75rem 0;
  font-size: 1.1rem;
}

.loading {
  text-align: center;
  padding: 3rem;
  color: #4a5568;
  font-size: 1.2rem;
}

@media (max-width: 768px) {
  .book-detail-container {
    padding: 1rem;
  }
  
  .book-info-section,
  .threads-section {
    padding: 1.5rem;
  }
  
  .book-content {
    flex-direction: column;
    align-items: center;
    gap: 1.5rem;
  }
  
  .book-cover {
    width: 160px;
  }
  
  .book-details {
    width: 100%;
  }
  
  .author-info {
    gap: 1rem;
  }
  
  .author-photo {
    width: 60px;
    height: 60px;
  }
  
  .book-header {
    flex-direction: column;
    gap: 1rem;
    align-items: stretch;
  }
  
  .book-header h3 {
    font-size: 1.5rem;
    text-align: center;
  }
  
  .thread-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  
  .thread-meta {
    flex-direction: column;
    gap: 0.5rem;
  }
}
</style>