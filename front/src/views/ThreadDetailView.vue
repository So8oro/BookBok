<template>
  <div v-if="thread" class="thread-detail-container">
    <!-- 책 정보 섹션 -->
    <div v-if="thread.book" class="book-info-section">
      <h3>📚 관련 도서</h3>
      <div class="book-card">
        <img :src="thread.book.cover" :alt="thread.book.title" class="book-cover" />
        <div class="book-details">
          <h4>{{ thread.book.title }}</h4>
          <p><strong>작가:</strong> {{ thread.book.author?.name }}</p>
          <p><strong>출판사:</strong> {{ thread.book.publisher }}</p>
          <p><strong>출판년도:</strong> {{ new Date(thread.book.pub_date).getFullYear() }}</p>
        </div>
      </div>
    </div>

    <!-- 쓰레드 내용 섹션 -->
    <div class="thread-content-section">
      <div class="thread-header">
        <h1>{{ isEditing ? '' : thread.title }}</h1>
        <input 
          v-if="isEditing" 
          v-model="editTitle" 
          class="edit-title-input"
          placeholder="제목을 입력하세요"
        />
        <div class="thread-meta">
          <span class="author">작성자: {{ thread.user.nickname }}</span>
          <span class="date">{{ formatDate(thread.created_at) }}</span>
          <span v-if="thread.updated_at !== thread.created_at" class="updated">
            (수정됨: {{ formatDate(thread.updated_at) }})
          </span>
        </div>
        <div v-if="authStore.user?.id === thread.user.id" class="action-buttons">
          <button v-if="!isEditing" @click="startEdit" class="edit-btn">수정</button>
          <button v-if="isEditing" @click="saveEdit" class="save-btn">저장</button>
          <button v-if="isEditing" @click="cancelEdit" class="cancel-btn">취소</button>
          <button @click="deleteThread" class="delete-btn">삭제</button>
        </div>
      </div>
      
      <div class="thread-content">
        <p v-if="!isEditing">{{ thread.content }}</p>
        <textarea 
          v-if="isEditing" 
          v-model="editContent" 
          class="edit-content-textarea"
          rows="10"
        ></textarea>
      </div>
    </div>

    <!-- 댓글 섹션 -->
    <div class="comments-section">
      <h3>💬 댓글 ({{ thread.comments?.length || 0 }})</h3>
      
      <!-- 댓글 작성 폼 -->
      <div v-if="authStore.isAuthenticated" class="comment-form">
        <textarea 
          v-model="newComment" 
          placeholder="댓글을 입력하세요..."
          class="comment-textarea"
          rows="3"
        ></textarea>
        <button @click="addComment" class="comment-submit-btn" :disabled="!newComment.trim()">
          댓글 작성
        </button>
      </div>
      <div v-else class="login-prompt">
        <p>댓글을 작성하려면 로그인이 필요합니다.</p>
      </div>

      <!-- 댓글 목록 -->
      <div class="comments-list">
        <div 
          v-for="comment in thread.comments" 
          :key="comment.id" 
          class="comment-item"
        >
          <CommentItem 
            :comment="comment" 
            :currentUserId="authStore.user?.id"
            @reply="handleReply"
            @edit="handleEditComment"
            @delete="handleDeleteComment"
          />
        </div>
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
import api from '@/api/axios'
import { useAuthStore } from '@/stores/auth'
import CommentItem from '@/components/CommentItem.vue'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()
const thread = ref(null)
const newComment = ref('')
const isEditing = ref(false)
const editTitle = ref('')
const editContent = ref('')

onMounted(async () => {
  await fetchThread()
})

const fetchThread = async () => {
  try {
    const res = await api.get(`/threads/${route.params.threadId}/`)
    thread.value = res.data
  } catch (err) {
    console.error('쓰레드를 불러오는데 실패했습니다:', err)
  }
}

const startEdit = () => {
  isEditing.value = true
  editTitle.value = thread.value.title
  editContent.value = thread.value.content
}

const saveEdit = async () => {
  try {
    await api.put(`/threads/${route.params.threadId}/update/`, {
      title: editTitle.value,
      content: editContent.value
    })
    
    await fetchThread()
    isEditing.value = false
    alert('쓰레드가 수정되었습니다.')
  } catch (err) {
    console.error('쓰레드 수정에 실패했습니다:', err)
    alert('쓰레드 수정에 실패했습니다.')
  }
}

const cancelEdit = () => {
  isEditing.value = false
  editTitle.value = ''
  editContent.value = ''
}

const deleteThread = async () => {
  const confirmDelete = confirm('정말 삭제하시겠습니까?')
  if (!confirmDelete) return

  try {
    await api.delete(`/threads/${route.params.threadId}/delete/`)
    alert('삭제되었습니다.')
    router.push('/')
  } catch (err) {
    console.error(err)
    alert('삭제에 실패했습니다.')
  }
}

const addComment = async () => {
  try {
    await api.post(`/threads/${route.params.threadId}/comments/`, {
      content: newComment.value
    })
    
    newComment.value = ''
    await fetchThread()
  } catch (err) {
    console.error('댓글 작성에 실패했습니다:', err)
    alert('댓글 작성에 실패했습니다.')
  }
}

const handleReply = async (parentId, content) => {
  try {
    await api.post(`/threads/${route.params.threadId}/comments/`, {
      content: content,
      parent: parentId
    })
    
    await fetchThread()
  } catch (err) {
    console.error('답글 작성에 실패했습니다:', err)
    alert('답글 작성에 실패했습니다.')
  }
}

const handleEditComment = async (commentId, content) => {
  try {
    await api.put(`/threads/comments/${commentId}/update/`, {
      content: content
    })
    
    await fetchThread()
  } catch (err) {
    console.error('댓글 수정에 실패했습니다:', err)
    alert('댓글 수정에 실패했습니다.')
  }
}

const handleDeleteComment = async (commentId) => {
  try {
    await api.delete(`/threads/comments/${commentId}/delete/`)
    
    await fetchThread()
  } catch (err) {
    console.error('댓글 삭제에 실패했습니다:', err)
    alert('댓글 삭제에 실패했습니다.')
  }
}

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleString('ko-KR')
}
</script>

<style scoped>
.thread-detail-container {
  max-width: 900px;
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

.thread-content-section {
  background-color: white;
  border-radius: 8px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.thread-header {
  border-bottom: 1px solid #eee;
  padding-bottom: 20px;
  margin-bottom: 20px;
}

.thread-header h1 {
  margin: 0 0 10px 0;
  color: #333;
}

.edit-title-input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1.5em;
  margin-bottom: 10px;
}

.thread-meta {
  display: flex;
  gap: 15px;
  color: #666;
  font-size: 0.9em;
  margin-bottom: 15px;
}

.action-buttons {
  display: flex;
  gap: 10px;
}

.edit-btn, .save-btn, .cancel-btn, .delete-btn {
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
}

.edit-btn {
  background-color: #28a745;
  color: white;
}

.save-btn {
  background-color: #007bff;
  color: white;
}

.cancel-btn {
  background-color: #6c757d;
  color: white;
}

.delete-btn {
  background-color: #dc3545;
  color: white;
}

.edit-content-textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
  resize: vertical;
}

.thread-content {
  line-height: 1.6;
  color: #333;
}

.comments-section {
  background-color: white;
  border-radius: 8px;
  padding: 30px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.comment-form {
  margin-bottom: 30px;
}

.comment-textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  resize: vertical;
  margin-bottom: 10px;
}

.comment-submit-btn {
  background-color: #007bff;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
}

.comment-submit-btn:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.login-prompt {
  text-align: center;
  color: #666;
  padding: 20px;
  background-color: #f8f9fa;
  border-radius: 4px;
  margin-bottom: 30px;
}

.comments-list {
  space-y: 20px;
}

.comment-item {
  margin-bottom: 20px;
}

.loading {
  text-align: center;
  padding: 50px;
  color: #666;
}
</style>