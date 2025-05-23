import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useThreadsStore = defineStore('threads', () => {
  const threads = ref([
    {
      bookId: 1,
      id: 1,
      title: '첫 스레드',
      content: '첫 내용',
    }
  ])

  const addThread = function(threadTitle, threadContent, bookId) {
    // 현재 threads에서 가장 큰 id를 찾아서 +1
    const nextId = threads.value.length > 0
      ? Math.max(...threads.value.map(t => t.id)) + 1
      : 0

    threads.value.push({
      bookId,
      id: nextId,
      title: threadTitle,
      content: threadContent,
    })
  }

  const getThreadById = (id) => {
    return threads.value.find((b) => String(b.id) === String(id))
  }

  return { threads, addThread, getThreadById }
}, {
  persist: true,
})
