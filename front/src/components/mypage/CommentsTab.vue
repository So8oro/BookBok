<template>
  <div class="comments-tab">
    <div v-if="comments.length === 0" class="empty-state">
      <div class="empty-icon">💭</div>
      <h3>아직 작성한 댓글이 없습니다</h3>
      <p>다른 사람들의 쓰레드에 댓글을 남겨보세요!</p>
      <router-link to="/threads" class="cta-button">
        쓰레드 둘러보기
      </router-link>
    </div>

    <div v-else class="comments-list">
      <div
        v-for="comment in comments"
        :key="comment.id"
        class="comment-card"
        @click="goToThread(comment.thread?.id)"
      >
        <div class="comment-header">
          <div class="thread-info">
            <div class="book-cover">
              <img
                v-if="comment.thread?.book?.image"
                :src="comment.thread.book.image"
                :alt="comment.thread.book.title || '도서'"
                @error="handleImageError"
              />
              <div v-else class="book-placeholder">
                <span class="book-icon">📖</span>
              </div>
            </div>
            <div class="thread-details">
              <h5 class="thread-title">{{ comment.thread?.title || '쓰레드 제목 없음' }}</h5>
              <p class="book-title">{{ comment.thread?.book?.title || '도서 정보 없음' }}</p>
            </div>
          </div>
          <div class="comment-meta">
            <span class="comment-date">{{ formatDate(comment.created_at) }}</span>
            <span v-if="comment.updated_at !== comment.created_at" class="edited-badge">
              수정됨
            </span>
          </div>
        </div>

        <div class="comment-content">
          <p class="comment-text">{{ comment.content }}</p>
        </div>

        <div class="comment-footer">
          <div class="comment-stats">
            <span class="like-count">
              <span class="like-icon">❤️</span>
              좋아요 {{ comment.like_count || 0 }}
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
  comments: {
    type: Array,
    default: () => []
  }
})

const router = useRouter()

const goToThread = (threadId) => {
  if (threadId) {
    router.push(`/threads/${threadId}`)
  }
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
</script>

<style scoped>
.comments-tab {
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

.comments-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.comment-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.2s ease;
  border: 2px solid transparent;
  border-left: 4px solid #3498db;
}

.comment-card:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  border-color: #3498db;
}

.comment-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 12px;
}

.thread-info {
  display: flex;
  gap: 12px;
  align-items: center;
  flex: 1;
}

.book-cover {
  width: 40px;
  height: 56px;
  border-radius: 4px;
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
  font-size: 1.2rem;
  color: white;
}

.thread-details {
  flex: 1;
  min-width: 0;
}

.thread-title {
  font-size: 1rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 4px 0;
  line-height: 1.3;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.book-title {
  font-size: 0.8rem;
  color: #7f8c8d;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.comment-meta {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
  flex-shrink: 0;
}

.comment-date {
  font-size: 0.8rem;
  color: #95a5a6;
}

.edited-badge {
  font-size: 0.7rem;
  color: #f39c12;
  background: #fef9e7;
  padding: 2px 6px;
  border-radius: 10px;
}

.comment-content {
  margin-bottom: 12px;
}

.comment-text {
  color: #2c3e50;
  line-height: 1.6;
  margin: 0;
  background: #f8f9fa;
  padding: 12px;
  border-radius: 8px;
  border-left: 3px solid #3498db;
}

.comment-footer {
  padding-top: 12px;
  border-top: 1px solid #e9ecef;
}

.comment-stats {
  display: flex;
  gap: 12px;
}

.like-count {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 0.8rem;
  color: #7f8c8d;
}

.like-icon {
  font-size: 0.9rem;
}



@media (max-width: 768px) {
  .comment-card {
    padding: 16px;
  }
  
  .comment-header {
    flex-direction: column;
    gap: 8px;
  }
  
  .comment-meta {
    align-items: flex-start;
    flex-direction: row;
    gap: 8px;
  }
  
  .thread-info {
    width: 100%;
  }
  

}
</style> 