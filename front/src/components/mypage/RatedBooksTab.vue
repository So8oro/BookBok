<template>
  <div class="rated-books-tab">
    <div v-if="books.length === 0" class="empty-state">
      <div class="empty-icon">📚</div>
      <h3>아직 평가한 도서가 없습니다</h3>
      <p>도서를 검색하고 태그로 평가해보세요!</p>
      <router-link to="/books" class="cta-button">
        도서 둘러보기
      </router-link>
    </div>

    <div v-else class="books-grid">
      <div
        v-for="book in books"
        :key="book.id"
        class="book-card"
        @click="goToBookDetail(book.id)"
      >
        <div class="book-cover">
          <img
            v-if="book.image"
            :src="book.image"
            :alt="book.title"
            @error="handleImageError"
          />
          <div v-else class="book-placeholder">
            <span class="book-icon">📖</span>
          </div>
        </div>

        <div class="book-info">
          <h4 class="book-title">{{ book.title }}</h4>
          <p class="book-author">{{ book.author?.name || '작가 미상' }}</p>
          
          <div class="book-tags">
            <span
              v-for="tag in book.user_tags.slice(0, 3)"
              :key="tag.id"
              class="tag"
              :title="tag.category_name"
            >
              <span class="tag-emoji">{{ tag.category_emoji }}</span>
              #{{ tag.name }}
            </span>
            <span v-if="book.user_tags.length > 3" class="more-tags">
              +{{ book.user_tags.length - 3 }}개
            </span>
          </div>

          <div class="rating-date">
            {{ formatDate(book.rating_date) }}에 평가
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  books: {
    type: Array,
    default: () => []
  }
})

const router = useRouter()

const goToBookDetail = (bookId) => {
  router.push(`/books/${bookId}`)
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
.rated-books-tab {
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

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 24px;
}

.book-card {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.2s ease;
  border: 2px solid transparent;
}

.book-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
  border-color: #3498db;
}

.book-cover {
  width: 100%;
  height: 200px;
  margin-bottom: 16px;
  border-radius: 8px;
  overflow: hidden;
  position: relative;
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
  font-size: 3rem;
  color: white;
}

.book-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.book-title {
  font-size: 1.1rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.book-author {
  color: #7f8c8d;
  font-size: 0.9rem;
  margin: 0;
}

.book-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin: 8px 0;
}

.tag {
  background: #f8f9fa;
  color: #495057;
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 4px;
}

.tag-emoji {
  font-size: 0.9rem;
}

.more-tags {
  background: #e9ecef;
  color: #6c757d;
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
}

.rating-date {
  color: #95a5a6;
  font-size: 0.8rem;
  margin-top: 4px;
}

@media (max-width: 768px) {
  .books-grid {
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: 16px;
  }
  
  .book-card {
    padding: 16px;
  }
  
  .book-cover {
    height: 160px;
  }
}

@media (max-width: 480px) {
  .books-grid {
    grid-template-columns: 1fr;
  }
}
</style> 