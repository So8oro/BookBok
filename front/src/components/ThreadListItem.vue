<template>
  <div>
    <h4>{{ thread.title }}</h4>
    <RouterLink
      :to="{name : 'thread',
      params:{'threadId': thread.id}}">
        Detail
    </RouterLink>
    <p>{{ thread.content }}</p>
    <hr>
  </div>
</template>

<script setup>
  const props = defineProps({
    thread: Object
  })
</script>

<style scoped>

</style>