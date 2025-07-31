<script setup lang="ts">
import api from '@/services/interceptor'
import type { Attempt } from '@/types/api'
import { onMounted, ref } from 'vue'

import ViewAttempt from '@/components/user/attempt/ViewAttempt.vue'

const attempts = ref<Attempt[]>([])

const fetchAttempts = async () => {
  try {
    const response = await api.get('/submission/')
    attempts.value = response.data
  } catch (error) {
    console.error('Failed to fetch attempts:', error)
  }
}

const attemptSelected = ref<Attempt | null>(null)

const viewDetails = (attempt?: Attempt) => {
  attemptSelected.value = attempt ?? null
}

onMounted(() => {
  fetchAttempts()
})
</script>

<template>
  <div>
    <h1>Your Attempts</h1>
    <table>
      <thead>
        <tr>
          <th>Quiz</th>
          <th>Date</th>
          <th>Score</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="attempt in attempts" :key="attempt.id">
          <td>{{ attempt.quiz_id }}</td>
          <td>{{ attempt.timestamp }}</td>
          <td>{{ attempt.score }}</td>
          <td>
            <button @click="viewDetails(attempt)">View Details</button>
            <RouterLink :to="`/quiz/${attempt.quiz_id}/attempt`">
              Reattempt
            </RouterLink>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
  <ViewAttempt
    v-if="attemptSelected"
    :attempt="attemptSelected"
    @close="viewDetails()"
  />
</template>

<style scoped>
table {
  border-collapse: collapse;
}

th,
td {
  padding: 12px 15px;
  border: 1px solid #ddd;
}

th {
  background-color: black;
}
</style>
