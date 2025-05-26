<template>
  <div v-if="threads.length" class="thread-list">
    <ThreadListItem
      v-for="thread in threads"
      :key="thread.id"
      :thread="thread"
    />
  </div>
</template>

<script setup>
import ThreadListItem from './ThreadListItem.vue'

defineProps({
  threads: {
    type: Array,
    required: true,
  },
})
</script>

<style scoped>
.thread-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
</style>
