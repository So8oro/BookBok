<template>
  <div class="threads-tab">
    <div v-if="threads.length === 0" class="empty-state">
      <div class="empty-icon">💬</div>
      <h3>아직 작성한 쓰레드가 없습니다</h3>
      <p>도서에 대한 생각을 나누어보세요!</p>
      <router-link to="/threads" class="cta-button">
        쓰레드 둘러보기
      </router-link>
    </div>

    <div v-else class="threads-list">
      <div
        v-for="thread in threads"
        :key="thread.id"
        class="thread-card"
        @click="goToThreadDetail(thread.id)"
      >
        <div class="thread-header">
          <div class="book-info">
            <div class="book-cover">
              <img
                v-if="thread.book?.image"
                :src="thread.book.image"
                :alt="thread.book.title"
                @error="handleImageError"
              />
              <div v-else class="book-placeholder">
                <span class="book-icon">📖</span>
              </div>
            </div>
            <div class="book-details">
              <h5 class="book-title">{{ thread.book?.title || '도서 정보 없음' }}</h5>
              <p class="book-author">{{ thread.book?.author?.name || '작가 미상' }}</p>
            </div>
          </div>
          <div class="thread-meta">
            <span class="thread-date">{{ formatDate(thread.created_at) }}</span>
            <span class="comment-count">
              <span class="comment-icon">💭</span>
              {{ thread.comment_count || 0 }}
            </span>
          </div>
        </div>

        <div class="thread-content">
          <h4 class="thread-title">{{ thread.title }}</h4>
          <p class="thread-excerpt">{{ getExcerpt(thread.content) }}</p>
        </div>

        <div class="thread-footer">
          <div class="thread-stats">
            <span class="view-count">
              <span class="view-icon">👁️</span>
              조회 {{ thread.view_count || 0 }}
            </span>
            <span class="like-count">
              <span class="like-icon">❤️</span>
              좋아요 {{ thread.like_count || 0 }}
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  threads: {
    type: Array,
    default: () => []
  }
})

const router = useRouter()

const goToThreadDetail = (threadId) => {
  router.push(`/threads/${threadId}`)
}



const handleImageError = (event) => {
  event.target.style.display = 'none'
  event.target.nextElementSibling.style.display = 'flex'
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  const now = new Date()
  const diffTime = Math.abs(now - date)
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
  
  if (diffDays === 1) return '어제'
  if (diffDays < 7) return `${diffDays}일 전`
  if (diffDays < 30) return `${Math.floor(diffDays / 7)}주 전`
  if (diffDays < 365) return `${Math.floor(diffDays / 30)}개월 전`
  return `${Math.floor(diffDays / 365)}년 전`
}

const getExcerpt = (content) => {
  if (!content) return ''
  return content.length > 150 ? content.substring(0, 150) + '...' : content
}
</script>

<style scoped>
.threads-tab {
  min-height: 400px;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  text-align: center;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 20px;
  opacity: 0.6;
}

.empty-state h3 {
  font-size: 1.5rem;
  color: #2c3e50;
  margin: 0 0 12px 0;
}

.empty-state p {
  color: #7f8c8d;
  margin: 0 0 24px 0;
}

.cta-button {
  background: #3498db;
  color: white;
  padding: 12px 24px;
  border-radius: 8px;
  text-decoration: none;
  font-weight: 500;
  transition: background-color 0.2s ease;
}

.cta-button:hover {
  background: #2980b9;
}

.threads-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.thread-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.2s ease;
  border: 2px solid transparent;
}

.thread-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
  border-color: #3498db;
}

.thread-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 16px;
}

.book-info {
  display: flex;
  gap: 12px;
  align-items: center;
}

.book-cover {
  width: 50px;
  height: 70px;
  border-radius: 6px;
  overflow: hidden;
  flex-shrink: 0;
}

.book-cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.book-placeholder {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
}

.book-icon {
  font-size: 1.5rem;
  color: white;
}

.book-details {
  flex: 1;
}

.book-title {
  font-size: 0.9rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 4px 0;
  line-height: 1.3;
}

.book-author {
  font-size: 0.8rem;
  color: #7f8c8d;
  margin: 0;
}

.thread-meta {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}

.thread-date {
  font-size: 0.8rem;
  color: #95a5a6;
}

.comment-count {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 0.8rem;
  color: #7f8c8d;
}

.comment-icon {
  font-size: 0.9rem;
}

.thread-content {
  margin-bottom: 16px;
}

.thread-title {
  font-size: 1.2rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 8px 0;
  line-height: 1.4;
}

.thread-excerpt {
  color: #555;
  line-height: 1.5;
  margin: 0;
}

.thread-footer {
  padding-top: 16px;
  border-top: 1px solid #e9ecef;
}

.thread-stats {
  display: flex;
  gap: 16px;
}

.view-count,
.like-count {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 0.8rem;
  color: #7f8c8d;
}

.view-icon,
.like-icon {
  font-size: 0.9rem;
}



@media (max-width: 768px) {
  .thread-card {
    padding: 20px;
  }
  
  .thread-header {
    flex-direction: column;
    gap: 12px;
  }
  
  .thread-meta {
    align-items: flex-start;
    flex-direction: row;
    gap: 12px;
  }
  

}
</style> 