<template>
  <li>
    <router-link :to="{ name: 'thread', params: { threadId: thread.id } }">
      <strong>{{ thread.title }}</strong>
    </router-link>
    <p>작성자: {{ thread.user.nickname }}</p>
    <p>{{ thread.content.slice(0, 50) }}...</p>
  </li>
</template>

<script setup>
defineProps({
  thread: {
    type: Object,
    required: true,
  },
})
</script>
