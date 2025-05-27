<template>
  <div class="landing-container">
    <!-- 히어로 섹션 -->
    <section class="hero-section">
      <div class="hero-content">
        <h1 class="hero-title">📚 북복에 오신 것을 환영합니다!</h1>
        <p class="hero-subtitle">책을 읽으면 복이 온다 ✨</p>
        <p class="hero-description">
          다양한 책들을 탐색하고, 독서 토론에 참여하며, 
          책 속에서 새로운 지혜와 행복을 찾아보세요.
        </p>
        
        <div class="hero-actions">
          <RouterLink :to="{ name: 'books' }" class="btn btn-primary hero-btn">
            📖 도서 둘러보기
          </RouterLink>
          <RouterLink :to="{ name: 'threads' }" class="btn btn-secondary hero-btn">
            💬 토론 참여하기
          </RouterLink>
        </div>
      </div>
      
      <div class="hero-image">
        <div class="floating-books">
          <div class="book-icon">📚</div>
          <div class="book-icon">📖</div>
          <div class="book-icon">📕</div>
          <div class="book-icon">📗</div>
          <div class="book-icon">📘</div>
          <div class="book-icon">📙</div>
        </div>
      </div>
    </section>

    <!-- 기능 소개 섹션 -->
    <section class="features-section">
      <div class="features-container">
        <h2>북복에서 할 수 있는 일들</h2>
        
        <div class="features-grid">
          <div class="feature-card card">
            <div class="feature-icon">📚</div>
            <h3>다양한 도서 탐색</h3>
            <p>카테고리별로 분류된 수많은 책들을 검색하고 탐색해보세요.</p>
          </div>
          
          <div class="feature-card card">
            <div class="feature-icon">💬</div>
            <h3>독서 토론</h3>
            <p>책에 대한 생각을 나누고 다른 독자들과 깊이 있는 토론을 나눠보세요.</p>
          </div>
          
          <div class="feature-card card">
            <div class="feature-icon">✍️</div>
            <h3>독서 기록</h3>
            <p>읽은 책에 대한 감상을 기록하고 다른 사람들과 공유해보세요.</p>
          </div>
          
          <div class="feature-card card">
            <div class="feature-icon">🌟</div>
            <h3>추천 시스템</h3>
            <p>취향에 맞는 책들을 추천받고 새로운 장르에 도전해보세요.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 추천 도서 섹션 -->
    <BookRecommendations />

    <!-- CTA 섹션 -->
    <section class="cta-section">
      <div class="cta-content card">
        <h2>지금 바로 시작해보세요!</h2>
        <p>북복과 함께 더 풍요로운 독서 생활을 만들어가세요.</p>
        <div class="cta-actions">
          <RouterLink v-if="!auth.isAuthenticated" :to="{ name: 'register' }" class="btn btn-primary">
            🚀 회원가입하기
          </RouterLink>
          <RouterLink v-else :to="{ name: 'books' }" class="btn btn-primary">
            📚 도서 탐색하기
          </RouterLink>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import BookRecommendations from '@/components/BookRecommendations.vue'

const auth = useAuthStore()
</script>

<style scoped>
.landing-container {
  min-height: 100vh;
  padding: 0;
}

/* 히어로 섹션 */
.hero-section {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 80vh;
  padding: 4rem 2rem;
  max-width: 1200px;
  margin: 0 auto;
  gap: 4rem;
}

.hero-content {
  flex: 1;
  max-width: 600px;
}

.hero-title {
  font-size: 3.5rem;
  font-weight: 800;
  color: white;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
  margin-bottom: 1rem;
  line-height: 1.2;
}

.hero-subtitle {
  font-size: 1.8rem;
  color: white;
  text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.5);
  margin-bottom: 1.5rem;
  font-weight: 600;
}

.hero-description {
  font-size: 1.2rem;
  color: white;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
  line-height: 1.6;
  margin-bottom: 3rem;
  background: rgba(255, 255, 255, 0.1);
  padding: 1.5rem;
  border-radius: 15px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.hero-actions {
  display: flex;
  gap: 1.5rem;
  flex-wrap: wrap;
}

.hero-btn {
  font-size: 1.1rem;
  padding: 1rem 2rem;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.2);
}

.hero-image {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
}

.floating-books {
  position: relative;
  width: 300px;
  height: 300px;
}

.book-icon {
  position: absolute;
  font-size: 3rem;
  animation: float 6s ease-in-out infinite;
  filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.2));
}

.book-icon:nth-child(1) {
  top: 10%;
  left: 20%;
  animation-delay: 0s;
}

.book-icon:nth-child(2) {
  top: 20%;
  right: 10%;
  animation-delay: 1s;
}

.book-icon:nth-child(3) {
  bottom: 30%;
  left: 10%;
  animation-delay: 2s;
}

.book-icon:nth-child(4) {
  bottom: 10%;
  right: 20%;
  animation-delay: 3s;
}

.book-icon:nth-child(5) {
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  animation-delay: 4s;
  font-size: 4rem;
}

.book-icon:nth-child(6) {
  top: 70%;
  left: 70%;
  animation-delay: 5s;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-20px);
  }
}

/* 기능 소개 섹션 */
.features-section {
  padding: 6rem 2rem;
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
}

.features-container {
  max-width: 1200px;
  margin: 0 auto;
  text-align: center;
}

.features-container h2 {
  font-size: 2.5rem;
  color: white;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
  margin-bottom: 4rem;
  font-weight: 700;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
}

.feature-card {
  text-align: center;
  padding: 3rem 2rem;
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.2);
}

.feature-icon {
  font-size: 4rem;
  margin-bottom: 1.5rem;
  display: block;
}

.feature-card h3 {
  font-size: 1.5rem;
  color: #2d3748;
  margin-bottom: 1rem;
  font-weight: 600;
}

.feature-card p {
  color: #4a5568;
  line-height: 1.6;
  font-size: 1rem;
}

/* CTA 섹션 */
.cta-section {
  padding: 6rem 2rem;
}

.cta-content {
  max-width: 600px;
  margin: 0 auto;
  text-align: center;
  padding: 4rem 3rem;
}

.cta-content h2 {
  font-size: 2.2rem;
  color: #2d3748;
  margin-bottom: 1rem;
  font-weight: 700;
}

.cta-content p {
  font-size: 1.2rem;
  color: #4a5568;
  margin-bottom: 2.5rem;
  line-height: 1.6;
}

.cta-actions {
  display: flex;
  justify-content: center;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .hero-section {
    flex-direction: column;
    text-align: center;
    padding: 2rem 1rem;
    gap: 2rem;
  }
  
  .hero-title {
    font-size: 2.5rem;
  }
  
  .hero-subtitle {
    font-size: 1.4rem;
  }
  
  .hero-description {
    font-size: 1rem;
    padding: 1rem;
  }
  
  .hero-actions {
    justify-content: center;
  }
  
  .floating-books {
    width: 250px;
    height: 250px;
  }
  
  .book-icon {
    font-size: 2.5rem;
  }
  
  .book-icon:nth-child(5) {
    font-size: 3rem;
  }
  
  .features-container h2 {
    font-size: 2rem;
  }
  
  .features-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .feature-card {
    padding: 2rem 1.5rem;
  }
  
  .cta-content {
    padding: 3rem 2rem;
  }
  
  .cta-content h2 {
    font-size: 1.8rem;
  }
}
</style>