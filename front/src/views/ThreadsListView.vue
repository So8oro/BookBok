<template>
  <div>
    <h1>📃 전체 쓰레드 목록</h1>
    <ThreadList :threads="threads" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import ThreadList from '@/components/ThreadList.vue'

const threads = ref([])

onMounted(async () => {
  try {
    const res = await axios.get('http://localhost:8000/api/v1/threads/')
    threads.value = res.data
  } catch (err) {
    console.error(err)
    alert('쓰레드 목록을 불러오지 못했습니다.')
  }
})
</script>
