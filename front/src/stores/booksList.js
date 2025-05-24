import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'

export const useBooksStore = defineStore('books', () => {
  const books = ref([])

  const fetchBooks = async (categoryId = null) => {
    let url = 'http://127.0.0.1:8000/api/v1/books/'
    if (categoryId) url += `?category=${categoryId}`

    const res = await axios.get(url)
    books.value = res.data
  }

  const getBookById = async (id) => {
  const res = await axios.get(`http://127.0.0.1:8000/api/v1/books/${id}/`)
  return res.data
  }

  return {
    books,
    fetchBooks, getBookById,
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

