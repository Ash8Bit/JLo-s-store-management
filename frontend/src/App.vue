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
import Inventory from './components/Inventory.vue'
import Calendar from './components/Calendar.vue'
import Orders from './components/Orders.vue'
import Reports from './components/Reports.vue'
</script>

<template>
  <!--<h1>{{ message }}</h1>-->

  <!-- <Dashboard /> -->
  <!-- <Inventory /> -->
  <!-- <Calendar /> -->
  <!-- <Orders /> -->
  <Reports />
</template>
