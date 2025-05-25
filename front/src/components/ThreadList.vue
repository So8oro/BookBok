<template>
  <ul v-show="threads.length">
    <ThreadListItem
      v-for="thread in threads"
      :key="thread.id"
      :thread="thread"
    />
  </ul>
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
