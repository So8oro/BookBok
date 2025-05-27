import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api/axios'

export const useTagsStore = defineStore('tags', () => {
  const tagCategories = ref([])
  const userBookTags = ref([])
  const bookTagStats = ref({})
  const loading = ref(false)
  const error = ref(null)

  // 태그 카테고리 목록 조회
  const fetchTagCategories = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/tags/categories/')
      tagCategories.value = response.data
    } catch (err) {
      error.value = err.response?.data?.error || '태그 카테고리를 불러오는데 실패했습니다.'
      console.error('태그 카테고리 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 특정 도서의 태그 통계 조회
  const fetchBookTagStats = async (bookId) => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/tags/books/${bookId}/stats/`)
      bookTagStats.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || '태그 통계를 불러오는데 실패했습니다.'
      console.error('태그 통계 조회 실패:', err)
      return null
    } finally {
      loading.value = false
    }
  }

  // 사용자가 특정 도서에 평가한 태그 목록 조회
  const fetchUserBookTags = async (bookId) => {
    const token = localStorage.getItem('access')
    if (!token) return []

    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/tags/books/${bookId}/user-tags/`)
      userBookTags.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || '사용자 태그를 불러오는데 실패했습니다.'
      console.error('사용자 태그 조회 실패:', err)
      return []
    } finally {
      loading.value = false
    }
  }

  // 도서에 태그 평가하기
  const rateBookTags = async (bookId, tagIds) => {
    const token = localStorage.getItem('access')
    if (!token) {
      error.value = '로그인이 필요합니다.'
      return false
    }

    loading.value = true
    error.value = null
    try {
      const response = await api.post(
        `/tags/books/${bookId}/rate/`,
        { tag_ids: tagIds }
      )
      
      // 평가 후 사용자 태그와 통계 다시 조회
      await Promise.all([
        fetchUserBookTags(bookId),
        fetchBookTagStats(bookId)
      ])
      
      return response.data
    } catch (err) {
      error.value = err.response?.data?.error || '태그 평가에 실패했습니다.'
      console.error('태그 평가 실패:', err)
      return false
    } finally {
      loading.value = false
    }
  }

  // 특정 태그 평가 삭제
  const deleteTagRating = async (bookId, tagId) => {
    const token = localStorage.getItem('access')
    if (!token) {
      error.value = '로그인이 필요합니다.'
      return false
    }

    loading.value = true
    error.value = null
    try {
      await api.delete(`/tags/books/${bookId}/tags/${tagId}/`)
      
      // 삭제 후 사용자 태그와 통계 다시 조회
      await Promise.all([
        fetchUserBookTags(bookId),
        fetchBookTagStats(bookId)
      ])
      
      return true
    } catch (err) {
      error.value = err.response?.data?.error || '태그 평가 삭제에 실패했습니다.'
      console.error('태그 평가 삭제 실패:', err)
      return false
    } finally {
      loading.value = false
    }
  }

  // 모든 태그 목록 (카테고리별로 정리)
  const allTags = computed(() => {
    const tags = []
    tagCategories.value.forEach(category => {
      category.tags.forEach(tag => {
        tags.push({
          ...tag,
          category_name: category.name,
          category_emoji: category.emoji
        })
      })
    })
    return tags
  })

  // 사용자가 선택한 태그 ID 목록
  const selectedTagIds = computed(() => {
    return userBookTags.value.map(rating => rating.tag)
  })

  return {
    // State
    tagCategories,
    userBookTags,
    bookTagStats,
    loading,
    error,
    
    // Computed
    allTags,
    selectedTagIds,
    
    // Actions
    fetchTagCategories,
    fetchBookTagStats,
    fetchUserBookTags,
    rateBookTags,
    deleteTagRating
  }
}) 