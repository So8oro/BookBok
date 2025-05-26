<template>
  <div class="comment-container">
    <div class="comment" :class="{ 'deleted-comment': comment.is_deleted }">
      <div class="comment-header">
        <span class="comment-author">{{ comment.user.nickname }}</span>
        <span class="comment-date">{{ formatDate(comment.created_at) }}</span>
        <span v-if="comment.updated_at !== comment.created_at" class="comment-updated">
          (수정됨)
        </span>
      </div>
      
      <div class="comment-content">
        <p v-if="!isEditing" :class="{ 'deleted-text': comment.is_deleted }">
          {{ comment.content }}
        </p>
        <textarea 
          v-if="isEditing" 
          v-model="editContent" 
          class="edit-textarea"
          rows="3"
        ></textarea>
      </div>
      
      <div class="comment-actions" v-if="!comment.is_deleted">
        <button 
          v-if="!comment.parent" 
          @click="toggleReply" 
          class="reply-btn"
        >
          답글
        </button>
        <button 
          v-if="currentUserId === comment.user.id && !isEditing" 
          @click="startEdit" 
          class="edit-btn"
        >
          수정
        </button>
        <button 
          v-if="isEditing" 
          @click="saveEdit" 
          class="save-btn"
        >
          저장
        </button>
        <button 
          v-if="isEditing" 
          @click="cancelEdit" 
          class="cancel-btn"
        >
          취소
        </button>
        <button 
          v-if="currentUserId === comment.user.id" 
          @click="deleteComment" 
          class="delete-btn"
        >
          삭제
        </button>
      </div>
    </div>

    <!-- 답글 작성 폼 (최상위 댓글에만 표시) -->
    <div v-if="showReplyForm && !comment.parent" class="reply-form">
      <textarea 
        v-model="replyContent" 
        placeholder="답글을 입력하세요..."
        class="reply-textarea"
        rows="3"
      ></textarea>
      <div class="reply-actions">
        <button @click="submitReply" class="submit-reply-btn" :disabled="!replyContent.trim()">
          답글 작성
        </button>
        <button @click="cancelReply" class="cancel-reply-btn">취소</button>
      </div>
    </div>

    <!-- 대댓글 목록 (최상위 댓글에만 표시) -->
    <div v-if="comment.replies && comment.replies.length > 0 && !comment.parent" class="replies-container">
      <CommentItem 
        v-for="reply in comment.replies" 
        :key="reply.id"
        :comment="reply"
        :currentUserId="currentUserId"
        @reply="(parentId, content) => $emit('reply', parentId, content)"
        @edit="(commentId, content) => $emit('edit', commentId, content)"
        @delete="(commentId) => $emit('delete', commentId)"
        class="reply-item"
      />
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const props = defineProps({
  comment: {
    type: Object,
    required: true
  },
  currentUserId: {
    type: Number,
    default: null
  }
})

const emit = defineEmits(['reply', 'edit', 'delete'])

const showReplyForm = ref(false)
const replyContent = ref('')
const isEditing = ref(false)
const editContent = ref('')

const toggleReply = () => {
  if (props.comment.parent) return
  
  showReplyForm.value = !showReplyForm.value
  if (!showReplyForm.value) {
    replyContent.value = ''
  }
}

const submitReply = () => {
  emit('reply', props.comment.id, replyContent.value)
  replyContent.value = ''
  showReplyForm.value = false
}

const cancelReply = () => {
  replyContent.value = ''
  showReplyForm.value = false
}

const startEdit = () => {
  isEditing.value = true
  editContent.value = props.comment.content
}

const saveEdit = () => {
  emit('edit', props.comment.id, editContent.value)
  isEditing.value = false
  editContent.value = ''
}

const cancelEdit = () => {
  isEditing.value = false
  editContent.value = ''
}

const deleteComment = () => {
  const confirmDelete = confirm('정말 삭제하시겠습니까?')
  if (confirmDelete) {
    emit('delete', props.comment.id)
  }
}

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleString('ko-KR')
}
</script>

<style scoped>
.comment-container {
  margin-bottom: 15px;
}

.comment {
  background-color: #f8f9fa;
  border-radius: 8px;
  padding: 15px;
  border-left: 3px solid #007bff;
}

.deleted-comment {
  background-color: #f5f5f5;
  border-left-color: #6c757d;
  opacity: 0.7;
}

.comment-header {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-bottom: 10px;
  font-size: 0.9em;
}

.comment-author {
  font-weight: bold;
  color: #333;
}

.comment-date, .comment-updated {
  color: #666;
  font-size: 0.8em;
}

.comment-content {
  margin-bottom: 10px;
}

.comment-content p {
  margin: 0;
  line-height: 1.5;
  color: #333;
}

.deleted-text {
  color: #999 !important;
  font-style: italic;
}

.edit-textarea {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  resize: vertical;
}

.comment-actions {
  display: flex;
  gap: 8px;
}

.reply-btn, .edit-btn, .save-btn, .cancel-btn, .delete-btn {
  padding: 4px 8px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
}

.reply-btn {
  background-color: #17a2b8;
  color: white;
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

.reply-form {
  margin-top: 15px;
  padding: 15px;
  background-color: #e9ecef;
  border-radius: 8px;
}

.reply-textarea {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
  resize: vertical;
  margin-bottom: 10px;
}

.reply-actions {
  display: flex;
  gap: 8px;
}

.submit-reply-btn, .cancel-reply-btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 12px;
}

.submit-reply-btn {
  background-color: #007bff;
  color: white;
}

.submit-reply-btn:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.cancel-reply-btn {
  background-color: #6c757d;
  color: white;
}

.replies-container {
  margin-top: 15px;
  margin-left: 20px;
  border-left: 2px solid #dee2e6;
  padding-left: 15px;
}

.reply-item {
  margin-bottom: 10px;
}

.reply-item .comment {
  background-color: #ffffff;
  border-left-color: #28a745;
}
</style> 