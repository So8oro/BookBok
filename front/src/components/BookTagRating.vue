<template>
  <div class="book-tag-rating">
    <!-- 태그 평가 섹션 -->
    <div class="tag-rating-section">
      <div class="section-header" @click="toggleExpanded" :class="{ 'clickable': !tagsStore.loading }">
        <h3 class="section-title">
          <span class="icon">🏷️</span>
          {{ hasUserRatings ? '태그 수정하기' : '이 책을 태그로 평가해보세요' }}
          <span class="expand-icon" :class="{ 'expanded': isExpanded }">
            {{ isExpanded ? '▼' : '▶' }}
          </span>
        </h3>
        <p class="section-description">
          {{ hasUserRatings ? '기존 평가를 수정하거나 새로운 태그를 추가해보세요' : '이 책의 특징을 가장 잘 나타내는 태그를 1-5개 선택해주세요' }}
        </p>
      </div>

      <!-- 현재 사용자 평가 요약 (평가가 있을 때만 표시) -->
      <div v-if="hasUserRatings && !isExpanded" class="current-ratings-summary">
        <div class="current-tags">
          <span
            v-for="tagId in selectedTags"
            :key="tagId"
            class="current-tag"
          >
            #{{ getTagName(tagId) }}
          </span>
        </div>
      </div>

      <!-- 펼쳐진 상태에서만 표시 -->
      <div v-if="isExpanded" class="expanded-content">
        <!-- 로딩 상태 -->
        <div v-if="tagsStore.loading" class="loading-state">
          <div class="spinner"></div>
          <p>태그를 불러오는 중...</p>
        </div>

        <!-- 태그 카테고리별 선택 -->
          <div class="tag-categories">
            <div 
              v-for="category in tagsStore.tagCategories" 
              :key="category.id"
              class="tag-category"
            >
              <h4 class="category-title">
                <span class="category-emoji">{{ category.emoji }}</span>
                {{ category.name }}
              </h4>
              
              <div class="tags-grid">
                <button
                  v-for="tag in category.tags"
                  :key="tag.id"
                  @click="toggleTag(tag.id)"
                  :class="[
                    'tag-button',
                    { 
                      'selected': selectedTags.includes(tag.id),
                      'disabled': !selectedTags.includes(tag.id) && selectedTags.length >= 5
                    }
                  ]"
                  :disabled="!selectedTags.includes(tag.id) && selectedTags.length >= 5"
                >
                  #{{ tag.name }}
                </button>
              </div>
            </div>
          </div>

          <!-- 선택된 태그 요약 -->
          <div v-if="selectedTags.length > 0" class="selected-tags-summary">
            <h4 class="summary-title">선택된 태그 ({{ selectedTags.length }}/5)</h4>
            <div class="selected-tags">
              <span
                v-for="tagId in selectedTags"
                :key="tagId"
                class="selected-tag"
                @click="removeTag(tagId)"
              >
                #{{ getTagName(tagId) }}
                <span class="remove-icon">×</span>
              </span>
            </div>
            
            <div class="action-buttons">
              <button 
                @click="saveRating"
                :disabled="tagsStore.loading"
                class="save-button"
              >
                <span v-if="tagsStore.loading" class="spinner-small"></span>
                {{ tagsStore.loading ? '저장 중...' : '평가 저장' }}
              </button>
              <button 
                @click="clearSelection"
                class="clear-button"
              >
                선택 초기화
              </button>
            </div>
          </div>

          <!-- 에러 메시지 -->
          <div v-if="tagsStore.error" class="error-message">
            {{ tagsStore.error }}
          </div>
        </div>
      </div>

    <!-- 태그 통계 섹션 -->
    <div class="tag-stats-section">
      <div class="section-header">
        <h3 class="section-title">
          <span class="icon">📊</span>
          독자들의 태그 평가
        </h3>
        <p class="section-description">
          다른 독자들이 이 책에 대해 어떻게 평가했는지 확인해보세요
        </p>
      </div>

      <div v-if="bookTagStats?.total_ratings > 0" class="stats-content">
        <div class="stats-header">
          <span class="total-ratings">총 {{ bookTagStats.total_ratings }}개의 평가가 있습니다</span>
        </div>
        
        <div class="tag-stats-list">
          <div
            v-for="stat in bookTagStats.tag_stats"
            :key="stat.tag_id"
            class="tag-stat-item"
          >
            <div class="tag-info">
              <span class="category-emoji">{{ stat.category_emoji }}</span>
              <span class="tag-name">#{{ stat.tag_name }}</span>
              <span class="tag-count">{{ stat.count }}명</span>
            </div>
            <div class="progress-bar">
              <div 
                class="progress-fill"
                :style="{ width: `${stat.percentage}%` }"
              ></div>
            </div>
            <span class="percentage">{{ stat.percentage }}%</span>
          </div>
        </div>
      </div>

      <div v-else class="no-stats">
        <div class="no-stats-icon">📝</div>
        <p>아직 태그 평가가 없습니다.</p>
        <p>첫 번째로 이 책을 평가해보세요!</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useTagsStore } from '@/stores/tags'

const props = defineProps({
  bookId: {
    type: [String, Number],
    required: true
  }
})

const tagsStore = useTagsStore()
const selectedTags = ref([])
const bookTagStats = ref({})
const isExpanded = ref(false)

// 사용자가 이미 평가했는지 확인
const hasUserRatings = computed(() => {
  return selectedTags.value.length > 0
})

// 펼치기/접기 토글
const toggleExpanded = () => {
  if (!tagsStore.loading) {
    isExpanded.value = !isExpanded.value
  }
}

// 태그 이름 가져오기
const getTagName = (tagId) => {
  for (const category of tagsStore.tagCategories) {
    const tag = category.tags.find(t => t.id === tagId)
    if (tag) return tag.name
  }
  return ''
}

// 태그 선택/해제
const toggleTag = (tagId) => {
  const index = selectedTags.value.indexOf(tagId)
  if (index > -1) {
    selectedTags.value.splice(index, 1)
  } else if (selectedTags.value.length < 5) {
    selectedTags.value.push(tagId)
  }
}

// 태그 제거
const removeTag = (tagId) => {
  const index = selectedTags.value.indexOf(tagId)
  if (index > -1) {
    selectedTags.value.splice(index, 1)
  }
}

// 선택 초기화
const clearSelection = () => {
  selectedTags.value = []
}

// 평가 저장
const saveRating = async () => {
  if (selectedTags.value.length === 0) return
  
  const result = await tagsStore.rateBookTags(props.bookId, selectedTags.value)
  if (result) {
    // 성공 시 통계 업데이트 및 접기
    await loadBookTagStats()
    isExpanded.value = false
  }
}

// 태그 통계 로드
const loadBookTagStats = async () => {
  const stats = await tagsStore.fetchBookTagStats(props.bookId)
  if (stats) {
    bookTagStats.value = stats
  }
}

// 사용자 태그 로드
const loadUserTags = async () => {
  const userTags = await tagsStore.fetchUserBookTags(props.bookId)
  selectedTags.value = userTags.map(rating => rating.tag)
  
  // 평가가 없으면 자동으로 펼치기
  if (selectedTags.value.length === 0) {
    isExpanded.value = true
  }
}

// 컴포넌트 마운트 시 데이터 로드
onMounted(async () => {
  await tagsStore.fetchTagCategories()
  await loadUserTags()
  await loadBookTagStats()
})

// bookId 변경 시 데이터 다시 로드
watch(() => props.bookId, async () => {
  await loadUserTags()
  await loadBookTagStats()
})
</script>

<style scoped>
.book-tag-rating {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.tag-rating-section,
.tag-stats-section {
  background: white;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.section-header {
  margin-bottom: 24px;
}

.section-header.clickable {
  cursor: pointer;
  transition: background-color 0.2s ease;
  padding: 16px;
  border-radius: 8px;
  margin: -16px -16px 24px -16px;
}

.section-header.clickable:hover {
  background-color: rgba(0, 123, 255, 0.05);
}

.section-title {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 1.25rem;
  font-weight: 600;
  color: #1a1a1a;
  margin: 0 0 8px 0;
}

.expand-icon {
  font-size: 1rem;
  color: #007bff;
  transition: transform 0.3s ease;
  margin-left: auto;
}

.expand-icon.expanded {
  transform: rotate(0deg);
}

.icon {
  font-size: 1.5rem;
}

.section-description {
  color: #666;
  margin: 0;
  font-size: 0.9rem;
}

.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 40px;
  color: #666;
}

.current-ratings-summary {
  margin-bottom: 16px;
  padding: 16px;
  background: #f8f9fa;
  border-radius: 8px;
  border-left: 4px solid #007bff;
}

.current-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.current-tag {
  background: #007bff;
  color: white;
  padding: 4px 12px;
  border-radius: 16px;
  font-size: 0.9rem;
  font-weight: 500;
}

.expanded-content {
  animation: slideDown 0.3s ease-out;
}

@keyframes slideDown {
  from {
    opacity: 0;
    max-height: 0;
    overflow: hidden;
  }
  to {
    opacity: 1;
    max-height: 1000px;
  }
}

.spinner {
  width: 32px;
  height: 32px;
  border: 3px solid #f3f3f3;
  border-top: 3px solid #007bff;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 12px;
}

.tag-category {
  margin-bottom: 24px;
}

.category-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 1rem;
  font-weight: 600;
  color: #333;
  margin: 0 0 12px 0;
}

.category-emoji {
  font-size: 1.2rem;
}

.tags-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tag-button {
  background: #f8f9fa;
  border: 2px solid #e9ecef;
  border-radius: 20px;
  padding: 8px 16px;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.2s ease;
  color: #495057;
}

.tag-button:hover:not(.disabled) {
  background: #e9ecef;
  border-color: #007bff;
}

.tag-button.selected {
  background: #007bff;
  border-color: #007bff;
  color: white;
}

.tag-button.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.selected-tags-summary {
  margin-top: 24px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 8px;
}

.summary-title {
  font-size: 1rem;
  font-weight: 600;
  color: #333;
  margin: 0 0 12px 0;
}

.selected-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}

.selected-tag {
  background: #007bff;
  color: white;
  padding: 6px 12px;
  border-radius: 16px;
  font-size: 0.9rem;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: background-color 0.2s ease;
}

.selected-tag:hover {
  background: #0056b3;
}

.remove-icon {
  font-weight: bold;
  font-size: 1.1rem;
}

.action-buttons {
  display: flex;
  gap: 12px;
}

.save-button,
.clear-button {
  padding: 10px 20px;
  border-radius: 6px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  gap: 8px;
}

.save-button {
  background: #28a745;
  color: white;
  border: none;
}

.save-button:hover:not(:disabled) {
  background: #218838;
}

.save-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.clear-button {
  background: #6c757d;
  color: white;
  border: none;
}

.clear-button:hover {
  background: #5a6268;
}

.spinner-small {
  width: 16px;
  height: 16px;
  border: 2px solid transparent;
  border-top: 2px solid currentColor;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

.error-message {
  background: #f8d7da;
  color: #721c24;
  padding: 12px;
  border-radius: 6px;
  margin-top: 16px;
}

.stats-content {
  margin-top: 16px;
}

.stats-header {
  margin-bottom: 20px;
}

.total-ratings {
  font-weight: 500;
  color: #666;
}

.tag-stats-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.tag-stat-item {
  display: grid;
  grid-template-columns: 1fr 200px 60px;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: #f8f9fa;
  border-radius: 8px;
}

.tag-info {
  display: flex;
  align-items: center;
  gap: 8px;
}

.tag-name {
  font-weight: 500;
  color: #333;
}

.tag-count {
  font-size: 0.9rem;
  color: #666;
}

.progress-bar {
  background: #e9ecef;
  border-radius: 10px;
  height: 8px;
  overflow: hidden;
}

.progress-fill {
  background: linear-gradient(90deg, #007bff, #0056b3);
  height: 100%;
  transition: width 0.3s ease;
}

.percentage {
  font-weight: 500;
  color: #007bff;
  text-align: right;
}

.no-stats {
  text-align: center;
  padding: 40px;
  color: #666;
}

.no-stats-icon {
  font-size: 3rem;
  margin-bottom: 16px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

@media (max-width: 768px) {
  .book-tag-rating {
    padding: 16px;
  }
  
  .tag-rating-section,
  .tag-stats-section {
    padding: 20px;
  }
  
  .tag-stat-item {
    grid-template-columns: 1fr;
    gap: 8px;
  }
  
  .progress-bar {
    order: 3;
  }
  
  .percentage {
    order: 2;
    text-align: left;
  }
}
</style> 