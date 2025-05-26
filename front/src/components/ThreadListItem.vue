<template>
  <div class="thread-item card">
    <div class="thread-header">
      <router-link 
        :to="{ name: 'thread', params: { threadId: thread.id } }"
        class="thread-title-link"
      >
        <h3 class="thread-title">{{ thread.title }}</h3>
      </router-link>
      <div class="thread-meta">
        <span class="thread-date">{{ formatDate(thread.created_at) }}</span>
      </div>
    </div>

    <div class="thread-content">
      <p class="thread-preview">{{ getPreview(thread.content) }}</p>
    </div>

    <div class="thread-footer">
      <div class="thread-author">
        <span class="author-icon">👤</span>
        <span class="author-name">{{ thread.user.nickname }}</span>
      </div>
      
      <div class="thread-stats">
        <span class="comments-count">
          💬 {{ thread.comments?.length || 0 }}개 댓글
        </span>
        <router-link 
          :to="{ name: 'thread', params: { threadId: thread.id } }"
          class="read-more-btn"
        >
          자세히 보기 →
        </router-link>
      </div>
    </div>

    <!-- 책 정보가 있는 경우 표시 -->
    <div v-if="thread.book" class="thread-book-info">
      <div class="book-tag">📚 관련 도서</div>
      <div class="book-details">
        <img :src="thread.book.cover" :alt="thread.book.title" class="book-thumbnail" />
        <div class="book-text">
          <span class="book-title">{{ thread.book.title }}</span>
          <span class="book-author">{{ thread.book.author.name }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  thread: {
    type: Object,
    required: true,
  },
})

const formatDate = (dateString) => {
  const date = new Date(dateString)
  const now = new Date()
  const diffTime = Math.abs(now - date)
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24))
  
  if (diffDays === 1) {
    return '오늘'
  } else if (diffDays === 2) {
    return '어제'
  } else if (diffDays <= 7) {
    return `${diffDays - 1}일 전`
  } else {
    return date.toLocaleDateString('ko-KR')
  }
}

const getPreview = (content) => {
  if (!content) return ''
  return content.length > 150 ? content.substring(0, 150) + '...' : content
}
</script>

<style scoped>
.thread-item {
  transition: all 0.3s ease;
  cursor: pointer;
  border: 2px solid transparent;
}

.thread-item:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
  border-color: rgba(102, 126, 234, 0.3);
}

.thread-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
  gap: 1rem;
}

.thread-title-link {
  text-decoration: none;
  flex: 1;
}

.thread-title {
  color: #2d3748;
  font-size: 1.3rem;
  font-weight: 700;
  margin: 0;
  line-height: 1.4;
  transition: color 0.3s ease;
}

.thread-title-link:hover .thread-title {
  color: #667eea;
}

.thread-meta {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.thread-date {
  background: rgba(102, 126, 234, 0.1);
  color: #667eea;
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
  font-size: 0.85rem;
  font-weight: 500;
  white-space: nowrap;
}

.thread-content {
  margin-bottom: 1.5rem;
}

.thread-preview {
  color: #4a5568;
  line-height: 1.6;
  font-size: 1rem;
  margin: 0;
}

.thread-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 1rem;
  border-top: 1px solid #e2e8f0;
  gap: 1rem;
}

.thread-author {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #4a5568;
  font-weight: 500;
}

.author-icon {
  font-size: 1rem;
}

.author-name {
  color: #667eea;
  font-weight: 600;
}

.thread-stats {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.comments-count {
  color: #666;
  font-size: 0.9rem;
  background: rgba(102, 126, 234, 0.05);
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
}

.read-more-btn {
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
  font-size: 0.9rem;
  transition: all 0.3s ease;
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
  border: 1px solid transparent;
}

.read-more-btn:hover {
  background: rgba(102, 126, 234, 0.1);
  border-color: #667eea;
}

.thread-book-info {
  margin-top: 1rem;
  padding: 1rem;
  background: rgba(102, 126, 234, 0.05);
  border-radius: 10px;
  border-left: 4px solid #667eea;
}

.book-tag {
  font-size: 0.8rem;
  color: #667eea;
  font-weight: 600;
  margin-bottom: 0.5rem;
}

.book-details {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.book-thumbnail {
  width: 40px;
  height: 60px;
  object-fit: cover;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.book-text {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.book-title {
  font-weight: 600;
  color: #2d3748;
  font-size: 0.9rem;
  line-height: 1.3;
}

.book-author {
  color: #666;
  font-size: 0.8rem;
}

@media (max-width: 768px) {
  .thread-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.75rem;
  }
  
  .thread-title {
    font-size: 1.2rem;
  }
  
  .thread-footer {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.75rem;
  }
  
  .thread-stats {
    width: 100%;
    justify-content: space-between;
  }
  
  .book-details {
    gap: 0.5rem;
  }
  
  .book-thumbnail {
    width: 35px;
    height: 50px;
  }
}
</style>
