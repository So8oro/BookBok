<template>
  <div >

    <img :src="book.cover" alt=""  style="width: 200px; height: auto;" >

    <p>{{ book.title }}
      <RouterLink :to="{name : 'book', params:{'bookId': book.id}}">Detail</RouterLink>
    </p>
      
  </div>
  
</template>

<script setup>
  const props = defineProps({
    book: Object
  })
  
</script>

<style scoped>

</style>