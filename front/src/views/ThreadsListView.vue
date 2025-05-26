<template>
  <div class="threads-container">
    <div class="threads-header">
      <h1>💬 전체 쓰레드 목록</h1>
      <p class="subtitle">북복 커뮤니티의 다양한 토론에 참여해보세요!</p>
    </div>

    <!-- 쓰레드 작성 버튼 -->
    <div class="create-thread-section">
      <RouterLink :to="{ name: 'threadCreate' }" class="btn btn-primary create-thread-btn">
        ✍️ 새 쓰레드 작성하기
      </RouterLink>
    </div>

    <!-- 쓰레드 목록 -->
    <div v-if="threads.length > 0" class="threads-content">
      <div class="threads-stats">
        <p>총 <strong>{{ threads.length }}</strong>개의 토론이 진행 중입니다</p>
      </div>
      
      <ThreadList :threads="threads" />
    </div>

    <!-- 쓰레드 없음 -->
    <div v-else-if="!isLoading" class="no-threads">
      <div class="no-threads-content">
        <div class="no-threads-icon">💭</div>
        <h3>아직 토론이 없습니다</h3>
        <p>첫 번째 토론을 시작해보세요!</p>
        <RouterLink :to="{ name: 'threadCreate' }" class="btn btn-primary">
          ✍️ 첫 토론 시작하기
        </RouterLink>
      </div>
    </div>

    <!-- 로딩 상태 -->
    <div v-else class="loading">
      쓰레드 목록을 불러오는 중...
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '@/api/axios'
import ThreadList from '@/components/ThreadList.vue'

const threads = ref([])
const isLoading = ref(true)

onMounted(async () => {
  try {
    const res = await api.get('/threads/')
    threads.value = res.data
  } catch (err) {
    console.error('쓰레드 목록을 불러오는데 실패했습니다:', err)
    alert('쓰레드 목록을 불러오지 못했습니다.')
  } finally {
    isLoading.value = false
  }
})
</script>

<style scoped>
.threads-container {
  padding: 2rem;
  max-width: 1000px;
  margin: 0 auto;
}

.threads-header {
  text-align: center;
  margin-bottom: 3rem;
}

.create-thread-section {
  text-align: center;
  margin-bottom: 3rem;
}

.create-thread-btn {
  font-size: 1.1rem;
  padding: 1rem 2.5rem;
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
}

.create-thread-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
}

.threads-content {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  padding: 2rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.threads-stats {
  margin-bottom: 2rem;
  padding: 1rem;
  background: rgba(102, 126, 234, 0.1);
  border-radius: 10px;
  text-align: center;
  color: #4a5568;
  font-weight: 500;
}

.threads-stats strong {
  color: #667eea;
  font-size: 1.2rem;
}

.no-threads {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 400px;
  margin: 2rem 0;
}

.no-threads-content {
  text-align: center;
  padding: 3rem;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 15px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.no-threads-icon {
  font-size: 5rem;
  margin-bottom: 1.5rem;
  opacity: 0.6;
}

.no-threads-content h3 {
  color: #2d3748;
  margin-bottom: 1rem;
  font-size: 1.5rem;
}

.no-threads-content p {
  color: #4a5568;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

@media (max-width: 768px) {
  .threads-container {
    padding: 1rem;
  }
  
  .threads-content {
    padding: 1.5rem;
  }
  
  .create-thread-btn {
    font-size: 1rem;
    padding: 0.75rem 2rem;
  }
  
  .no-threads-content {
    padding: 2rem;
  }
  
  .no-threads-icon {
    font-size: 4rem;
  }
}
</style>
