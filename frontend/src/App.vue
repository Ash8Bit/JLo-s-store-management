<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'

const message = ref('Loading...')

onMounted(async () => {
  try {
    const response = await fetch('http://127.0.0.1:5000/api/hello')
    const data = await response.json()
    message.value = data.message
  } catch (error) {
    message.value = 'Error connecting to Flask backend.'
    console.error(error)
  }
})
</script>

<template>
  <!--<h1>{{ message }}</h1>-->

  <!-- <Dashboard /> -->
  <!-- <Inventory /> -->
  <!-- <Calendar /> -->
  <!-- <Orders /> -->
  <RouterView></RouterView>
</template>
