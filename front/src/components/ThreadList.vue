<template>
  <div>
    <ThreadListItem
      v-for="thread in store.threads"
      :key="thread.id"
      :thread="thread"
    />
  </div>
</template>

<script setup>
  import { useThreadsStore } from '@/stores/threadList';
  import ThreadListItem from './ThreadListItem.vue';

  const store = useThreadsStore()

</script>

<style scoped>

</style>