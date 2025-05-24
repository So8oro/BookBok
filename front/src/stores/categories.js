import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useCategoriesStore = defineStore('categories', () => {
  const categories = ref([])

  const fetchCategories = async () => {
    try {
      const res = await axios.get('http://127.0.0.1:8000/api/v1/books/categories/')
      categories.value = res.data
    } catch (error) {
      console.error('카테고리 불러오기 실패:', error)
    }
  }

  return { categories, fetchCategories }
})