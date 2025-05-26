<template>
  <div class="book-card card">
    <div class="book-image-container">
      <img :src="book.cover" :alt="book.title" class="book-cover" />
      <div class="book-overlay">
        <RouterLink 
          :to="{name : 'book', params:{'bookId': book.id}}" 
          class="btn btn-primary view-detail-btn"
        >
          📖 상세보기
        </RouterLink>
      </div>
    </div>
    
    <div class="book-info">
      <h3 class="book-title">{{ book.title }}</h3>
      <p class="book-author">✍️ {{ book.author.name }}</p>
      <p class="book-publisher">🏢 {{ book.publisher }}</p>
      <div class="book-rating">
        <span class="rating-stars">
          {{ getStarRating(book.customer_review_rank) }}
        </span>
        <span class="rating-number">({{ book.customer_review_rank }}/10)</span>
      </div>
      <p class="book-description">{{ getShortDescription(book.description) }}</p>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  book: Object
})

const getShortDescription = (description) => {
  if (!description) return ''
  return description.length > 100 ? description.substring(0, 100) + '...' : description
}

const getStarRating = (rating) => {
  const stars = Math.round(rating / 2) // 10점 만점을 5점 만점으로 변환
  return '⭐'.repeat(stars) + '☆'.repeat(5 - stars)
}
</script>

<style scoped>
.book-card {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
  transition: all 0.3s ease;
  cursor: pointer;
}

.book-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.2);
}

.book-image-container {
  position: relative;
  width: 100%;
  height: 300px;
  overflow: hidden;
  border-radius: 10px 10px 0 0;
  background: linear-gradient(135deg, #f8f9fa, #e9ecef);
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
  transform: translateY(20px);
  transition: transform 0.3s ease;
}

.book-card:hover .view-detail-btn {
  transform: translateY(0);
}

.book-info {
  padding: 1.5rem;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.book-title {
  font-size: 1.2rem;
  font-weight: 700;
  color: #2d3748;
  margin: 0;
  line-height: 1.3;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.book-author {
  color: #667eea;
  font-weight: 600;
  margin: 0;
  font-size: 1rem;
}

.book-publisher {
  color: #666;
  font-size: 0.9rem;
  margin: 0;
}

.book-rating {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin: 0.5rem 0;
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
  flex: 1;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

@media (max-width: 768px) {
  .book-image-container {
    height: 250px;
  }
  
  .book-info {
    padding: 1rem;
  }
  
  .book-title {
    font-size: 1.1rem;
  }
  
  .book-author {
    font-size: 0.9rem;
  }
}
</style>