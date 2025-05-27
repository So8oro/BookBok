<template>
  <div class="mypage">
    <div class="container">
      <!-- 헤더 -->
      <div class="page-header">
        <h1 class="page-title">
          <span class="icon">👤</span>
          마이페이지
        </h1>
        <p class="page-description">나의 독서 활동과 커뮤니티 참여 현황을 확인해보세요</p>
      </div>

      <!-- 로딩 상태 -->
      <div v-if="myPageStore.loading" class="loading-container">
        <div class="spinner"></div>
        <p>데이터를 불러오는 중...</p>
      </div>

      <!-- 에러 상태 -->
      <div v-else-if="myPageStore.error" class="error-container">
        <div class="error-icon">⚠️</div>
        <p>{{ myPageStore.error }}</p>
        <button @click="myPageStore.fetchAllData()" class="retry-button">
          다시 시도
        </button>
      </div>

      <!-- 메인 콘텐츠 -->
      <div v-else class="mypage-content">
        <!-- 프로필 섹션 -->
        <div class="profile-section">
          <div class="profile-card">
            <div class="profile-avatar">
              <span class="avatar-icon">📚</span>
            </div>
            <div class="profile-info">
              <h2 class="profile-name">{{ myPageStore.profile.nickname }}</h2>
              <p class="profile-email">{{ myPageStore.profile.email }}</p>
              <p class="profile-joined">
                가입일: {{ formatDate(myPageStore.profile.date_joined) }}
              </p>
            </div>
          </div>
        </div>

        <!-- 활동 통계 섹션 -->
        <div class="stats-section">
          <h3 class="section-title">
            <span class="icon">📊</span>
            활동 통계
          </h3>
          <div class="stats-grid">
            <div class="stat-card">
              <div class="stat-icon">📖</div>
              <div class="stat-number">{{ myPageStore.stats.rated_books_count }}</div>
              <div class="stat-label">평가한 도서</div>
            </div>
            <div class="stat-card">
              <div class="stat-icon">🏷️</div>
              <div class="stat-number">{{ myPageStore.stats.total_tag_ratings }}</div>
              <div class="stat-label">태그 평가</div>
            </div>
            <div class="stat-card">
              <div class="stat-icon">💬</div>
              <div class="stat-number">{{ myPageStore.stats.threads_count }}</div>
              <div class="stat-label">작성한 쓰레드</div>
            </div>
            <div class="stat-card">
              <div class="stat-icon">💭</div>
              <div class="stat-number">{{ myPageStore.stats.comments_count }}</div>
              <div class="stat-label">작성한 댓글</div>
            </div>
          </div>
        </div>

        <!-- 탭 네비게이션 -->
        <div class="tabs-section">
          <div class="tabs-nav">
            <button
              v-for="tab in tabs"
              :key="tab.id"
              @click="activeTab = tab.id"
              :class="['tab-button', { active: activeTab === tab.id }]"
            >
              <span class="tab-icon">{{ tab.icon }}</span>
              {{ tab.label }}
              <span class="tab-count">({{ getTabCount(tab.id) }})</span>
            </button>
          </div>

          <!-- 탭 콘텐츠 -->
          <div class="tab-content">
            <!-- 평가한 도서 탭 -->
            <div v-if="activeTab === 'books'" class="tab-panel">
              <RatedBooksTab :books="myPageStore.ratedBooks" />
            </div>

            <!-- 작성한 쓰레드 탭 -->
            <div v-if="activeTab === 'threads'" class="tab-panel">
              <ThreadsTab :threads="myPageStore.threads" />
            </div>

            <!-- 작성한 댓글 탭 -->
            <div v-if="activeTab === 'comments'" class="tab-panel">
              <CommentsTab :comments="myPageStore.comments" />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useMyPageStore } from '@/stores/mypage'
import RatedBooksTab from '@/components/mypage/RatedBooksTab.vue'
import ThreadsTab from '@/components/mypage/ThreadsTab.vue'
import CommentsTab from '@/components/mypage/CommentsTab.vue'

const myPageStore = useMyPageStore()
const activeTab = ref('books')

const tabs = [
  { id: 'books', label: '평가한 도서', icon: '📚' },
  { id: 'threads', label: '작성한 쓰레드', icon: '💬' },
  { id: 'comments', label: '작성한 댓글', icon: '💭' }
]

const getTabCount = (tabId) => {
  switch (tabId) {
    case 'books':
      return myPageStore.ratedBooks.length
    case 'threads':
      return myPageStore.threads.length
    case 'comments':
      return myPageStore.comments.length
    default:
      return 0
  }
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('ko-KR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

onMounted(() => {
  myPageStore.fetchAllData()
})
</script>

<style scoped>
.mypage {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 20px 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.page-header {
  text-align: center;
  margin-bottom: 40px;
}

.page-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: #2c3e50;
  margin: 0 0 12px 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.page-description {
  font-size: 1.1rem;
  color: #7f8c8d;
  margin: 0;
}

.loading-container,
.error-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  text-align: center;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #3498db;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 20px;
}

.error-icon {
  font-size: 3rem;
  margin-bottom: 16px;
}

.retry-button {
  background: #3498db;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 500;
  margin-top: 16px;
  transition: background-color 0.2s ease;
}

.retry-button:hover {
  background: #2980b9;
}

.mypage-content {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

.profile-section {
  display: flex;
  justify-content: center;
}

.profile-card {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  display: flex;
  align-items: center;
  gap: 24px;
  min-width: 400px;
}

.profile-avatar {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.avatar-icon {
  font-size: 2rem;
}

.profile-info {
  flex: 1;
}

.profile-name {
  font-size: 1.5rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 8px 0;
}

.profile-email {
  color: #7f8c8d;
  margin: 0 0 4px 0;
}

.profile-joined {
  color: #95a5a6;
  font-size: 0.9rem;
  margin: 0;
}

.stats-section {
  background: white;
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.section-title {
  font-size: 1.5rem;
  font-weight: 600;
  color: #2c3e50;
  margin: 0 0 24px 0;
  display: flex;
  align-items: center;
  gap: 8px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 24px;
  border-radius: 12px;
  text-align: center;
  transition: transform 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
}

.stat-icon {
  font-size: 2rem;
  margin-bottom: 12px;
}

.stat-number {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 8px;
}

.stat-label {
  font-size: 0.9rem;
  opacity: 0.9;
}

.tabs-section {
  background: white;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.tabs-nav {
  display: flex;
  border-bottom: 1px solid #e9ecef;
}

.tab-button {
  flex: 1;
  background: none;
  border: none;
  padding: 20px 16px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  color: #7f8c8d;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  border-bottom: 3px solid transparent;
}

.tab-button:hover {
  background: #f8f9fa;
  color: #495057;
}

.tab-button.active {
  color: #3498db;
  border-bottom-color: #3498db;
  background: #f8f9fa;
}

.tab-icon {
  font-size: 1.2rem;
}

.tab-count {
  font-size: 0.9rem;
  color: #95a5a6;
}

.tab-content {
  padding: 32px;
}

.tab-panel {
  min-height: 400px;
}

.icon {
  font-size: 1.5rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

@media (max-width: 768px) {
  .page-title {
    font-size: 2rem;
  }
  
  .profile-card {
    flex-direction: column;
    text-align: center;
    min-width: auto;
    width: 100%;
  }
  
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .tabs-nav {
    flex-direction: column;
  }
  
  .tab-button {
    justify-content: flex-start;
    padding: 16px 20px;
  }
}

@media (max-width: 480px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style> 