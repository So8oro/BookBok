<template>
  <div >

    <img :src="book.fields.cover" alt=""  style="width: 200px; height: auto;" >

    <p>{{ book.fields.title }}
      <RouterLink :to="{name : 'book', params:{'bookId': book.pk}}">Detail</RouterLink>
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