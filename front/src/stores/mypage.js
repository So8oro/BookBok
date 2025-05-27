import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/api/axios'

export const useMyPageStore = defineStore('mypage', () => {
  const profile = ref({})
  const stats = ref({})
  const ratedBooks = ref([])
  const threads = ref([])
  const comments = ref([])
  const loading = ref(false)
  const error = ref(null)

  // 프로필 정보 조회
  const fetchProfile = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/accounts/profile/')
      profile.value = response.data
    } catch (err) {
      error.value = err.response?.data?.error || '프로필 정보를 불러오는데 실패했습니다.'
      console.error('프로필 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 활동 통계 조회
  const fetchStats = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/accounts/stats/')
      stats.value = response.data
    } catch (err) {
      error.value = err.response?.data?.error || '활동 통계를 불러오는데 실패했습니다.'
      console.error('통계 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 평가한 도서 목록 조회
  const fetchRatedBooks = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/accounts/rated-books/')
      ratedBooks.value = response.data
    } catch (err) {
      error.value = err.response?.data?.error || '평가한 도서 목록을 불러오는데 실패했습니다.'
      console.error('평가한 도서 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 작성한 쓰레드 목록 조회
  const fetchThreads = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/accounts/threads/')
      threads.value = response.data
    } catch (err) {
      error.value = err.response?.data?.error || '쓰레드 목록을 불러오는데 실패했습니다.'
      console.error('쓰레드 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 작성한 댓글 목록 조회
  const fetchComments = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/accounts/comments/')
      comments.value = response.data
    } catch (err) {
      error.value = err.response?.data?.error || '댓글 목록을 불러오는데 실패했습니다.'
      console.error('댓글 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 모든 데이터 한번에 로드
  const fetchAllData = async () => {
    await Promise.all([
      fetchProfile(),
      fetchStats(),
      fetchRatedBooks(),
      fetchThreads(),
      fetchComments()
    ])
  }

  return {
    // State
    profile,
    stats,
    ratedBooks,
    threads,
    comments,
    loading,
    error,
    
    // Actions
    fetchProfile,
    fetchStats,
    fetchRatedBooks,
    fetchThreads,
    fetchComments,
    fetchAllData
  }
}) 