import { ref } from 'vue'
import { defineStore } from 'pinia'
import api from '@/api/axios'

export const useAuthorsStore = defineStore('authors', () => {
  const authors = ref([])

  const fetchAuthors = async (params = {}) => {
    try {
      const queryParams = new URLSearchParams()
      
      // 검색 필터
      if (params.search_query) {
        queryParams.append('search_query', params.search_query)
      }
      
      const url = `/authors/${queryParams.toString() ? '?' + queryParams.toString() : ''}`
      const res = await api.get(url)
      authors.value = res.data
    } catch (error) {
      console.error('작가 목록을 불러오는데 실패했습니다:', error)
      authors.value = []
    }
  }

  const getAuthorById = async (id) => {
    try {
      const res = await api.get(`/authors/${id}/`)
      return res.data
    } catch (error) {
      console.error('작가 정보를 불러오는데 실패했습니다:', error)
      throw error
    }
  }

  return {
    authors,
    fetchAuthors, 
    getAuthorById,
  }
}) 