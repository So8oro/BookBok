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
          <img :src="targetBook.author.photo" alt="작가 사진" class="author-photo" />
          <div class="author-details">
            <h5>{{ targetBook.author.name }}</h5>
            <p>{{ targetBook.author.info }}</p>
          </div>
        </div>
      </div>
    </div>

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
  max-width: 900px;
  margin: 0 auto;
  padding: 20px;
}

.book-info-section {
  background-color: white;
  border-radius: 8px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.book-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 1px solid #eee;
}

.book-header h3 {
  margin: 0;
  color: #333;
  font-size: 1.8em;
}

.create-thread-btn {
  background-color: #007bff;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
}

.create-thread-btn:hover {
  background-color: #0056b3;
}

.book-content {
  display: flex;
  gap: 30px;
  margin-bottom: 30px;
}

.book-cover {
  width: 200px;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  object-fit: contain;
  flex-shrink: 0;
}

.book-details {
  flex: 1;
}

.book-description {
  line-height: 1.6;
  color: #333;
  margin-bottom: 20px;
}

.book-meta p {
  margin: 8px 0;
  color: #666;
}

.author-section {
  border-top: 1px solid #eee;
  padding-top: 20px;
}

.author-section h4 {
  margin: 0 0 15px 0;
  color: #333;
}

.author-info {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}

.author-photo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  background-color: #f8f9fa;
  border: 2px solid #e9ecef;
  flex-shrink: 0;
}

.author-details h5 {
  margin: 0 0 10px 0;
  color: #333;
}

.author-details p {
  margin: 0;
  color: #666;
  line-height: 1.5;
}

.threads-section {
  background-color: white;
  border-radius: 8px;
  padding: 30px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.threads-section h3 {
  margin: 0 0 20px 0;
  color: #333;
  border-bottom: 1px solid #eee;
  padding-bottom: 10px;
}

.threads-list {
  space-y: 15px;
}

.thread-item {
  border: 1px solid #e9ecef;
  border-radius: 8px;
  padding: 20px;
  cursor: pointer;
  transition: all 0.2s ease;
  margin-bottom: 15px;
}

.thread-item:hover {
  border-color: #007bff;
  box-shadow: 0 2px 8px rgba(0,123,255,0.1);
}

.thread-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.thread-header h4 {
  margin: 0;
  color: #333;
  font-size: 1.1em;
}

.thread-date {
  color: #666;
  font-size: 0.9em;
}

.thread-preview {
  color: #666;
  line-height: 1.5;
  margin: 10px 0;
}

.thread-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.9em;
  color: #888;
}

.no-threads {
  text-align: center;
  padding: 40px;
  color: #666;
}

.no-threads p {
  margin: 10px 0;
}

.loading {
  text-align: center;
  padding: 50px;
  color: #666;
}

@media (max-width: 768px) {
  .book-content {
    flex-direction: column;
    align-items: center;
    gap: 20px;
  }
  
  .book-cover {
    width: 160px;
  }
  
  .book-details {
    width: 100%;
  }
  
  .author-info {
    gap: 15px;
  }
  
  .author-photo {
    width: 60px;
    height: 60px;
  }
  
  .book-header {
    flex-direction: column;
    gap: 15px;
    align-items: stretch;
  }
  
  .thread-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .thread-meta {
    flex-direction: column;
    gap: 5px;
  }
}
</style>