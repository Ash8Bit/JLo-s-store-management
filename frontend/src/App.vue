<script setup>
import { ref, onMounted } from 'vue'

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

import Dashboard from './components/Dashboard.vue'
</script>

<template>
  <!--<h1>{{ message }}</h1>-->

  <Dashboard />
</template>
