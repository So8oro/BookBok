import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import api from '@/api/axios'

export const useBooksStore = defineStore('books', () => {
  const books = ref([])

  const fetchBooks = async (params = {}) => {
    try {
      const queryParams = new URLSearchParams()
      
      // 카테고리 필터
      if (params.category) {
        queryParams.append('category', params.category)
      }
      
      // 검색 필터
      if (params.search_query) {
        queryParams.append('search_type', params.search_type || 'all')
        queryParams.append('search_query', params.search_query)
      }
      
      const url = `/books/${queryParams.toString() ? '?' + queryParams.toString() : ''}`
      const res = await api.get(url)
      books.value = res.data
    } catch (error) {
      console.error('도서 목록을 불러오는데 실패했습니다:', error)
      books.value = []
    }
  }

  const getBookById = async (id) => {
    try {
      const res = await api.get(`/books/${id}/`)
      return res.data
    } catch (error) {
      console.error('도서 정보를 불러오는데 실패했습니다:', error)
      throw error
    }
  }

  return {
    books,
    fetchBooks, 
    getBookById,
  }
})

// export const useBooksStore = defineStore('books', () => {
  
  
//   const books = ref( [
//     {
//         "model": "books.book",
//         "pk": 1,
//         "fields": {
//             "title": "sample",
//             "description": "sample",
//             "isbn": "123",
//             "cover": "https://image.aladin.co.kr/product/4086/97/cover500/8936434128_2.jpg",
//             "publisher": "sample",
//             "pub_date": "2014-05-19",
//             "author": "sample",
//             "author_info": "sample",
//             "author_photo": "https://image.aladin.co.kr/author/photo/49154/49154_2.jpg",
//             "customer_review_rank": 10,
//             "subTitle": "subTitle",
//             "category": 1,
//             "recommends": [
//                 1,
//             ]
//         }
//     },
// ]
// )

