<template>
  <div class="thread-create-container">
    <h1>📢 쓰레드 작성</h1>
    
    <!-- 책 정보 표시 -->
    <div v-if="bookInfo" class="book-info-section">
      <h3>📚 선택된 책</h3>
      <div class="book-card">
        <img :src="bookInfo.cover" :alt="bookInfo.title" class="book-cover" />
        <div class="book-details">
          <h4>{{ bookInfo.title }}</h4>
          <p><strong>작가:</strong> {{ bookInfo.author?.name }}</p>
          <p><strong>출판사:</strong> {{ bookInfo.publisher }}</p>
          <p><strong>출판년도:</strong> {{ new Date(bookInfo.pub_date).getFullYear() }}</p>
        </div>
      </div>
    </div>

    <!-- 쓰레드 작성 폼 -->
    <div class="thread-form">
      <input 
        v-model="title" 
        placeholder="제목을 입력하세요" 
        class="title-input"
      />
      <textarea 
        v-model="content" 
        placeholder="내용을 입력하세요"
        class="content-textarea"
        rows="10"
      ></textarea>
      <div class="button-group">
        <button @click="createThread" class="submit-btn" :disabled="!title || !content">등록</button>
        <button @click="goBack" class="cancel-btn">취소</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '@/api/axios'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const title = ref('')
const content = ref('')
const bookInfo = ref(null)
const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

onMounted(async () => {
  const bookId = route.query.bookId
  if (bookId) {
    try {
      const res = await api.get(`/books/${bookId}/`)
      bookInfo.value = res.data
    } catch (err) {
      console.error('책 정보를 불러오는데 실패했습니다:', err)
    }
  }
})

const createThread = async () => {
  try {
    const bookId = route.query.bookId
    const res = await api.post('/threads/create/', {
      title: title.value,
      content: content.value,
      book: bookId,
    })
    
    alert('쓰레드가 성공적으로 작성되었습니다!')
    router.push({ name: 'thread', params: { threadId: res.data.id } })
  } catch (err) {
    console.error(err)
    alert('쓰레드 작성에 실패했습니다.')
  }
}

const goBack = () => {
  router.go(-1)
}
</script>

<style scoped>
.thread-create-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.book-info-section {
  background-color: #f8f9fa;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 30px;
}

.book-card {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}

.book-cover {
  width: 120px;
  height: auto;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.book-details h4 {
  margin: 0 0 10px 0;
  color: #333;
  font-size: 1.2em;
}

.book-details p {
  margin: 5px 0;
  color: #666;
}

.thread-form {
  background-color: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.title-input {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 16px;
  margin-bottom: 15px;
}

.content-textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
  resize: vertical;
  margin-bottom: 20px;
}

.button-group {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
}

.submit-btn, .cancel-btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
}

.submit-btn {
  background-color: #007bff;
  color: white;
}

.submit-btn:hover:not(:disabled) {
  background-color: #0056b3;
}

.submit-btn:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.cancel-btn {
  background-color: #6c757d;
  color: white;
}

.cancel-btn:hover {
  background-color: #545b62;
}
</style>
