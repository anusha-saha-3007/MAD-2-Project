<script setup lang="ts">
import type { Quiz } from '@/types/api'
import { isQuizToday } from '@/utils/quiz'

defineProps<{
  quiz: Quiz
}>()
</script>

<template>
  <div>
    <h3>{{ quiz.name }}</h3>
    <p>{{ quiz.description }}</p>
    <p>Date: {{ quiz.date }}</p>
    <p>Duration: {{ quiz.duration }} minutes</p>
    <RouterLink
      v-if="isQuizToday(quiz)"
      :to="{ name: 'quiz-attempt', params: { id: quiz.id } }"
      class="start-quiz"
    >
      Start Quiz
    </RouterLink>
    <p v-else class="not-available">Quiz is not available today.</p>
  </div>
</template>

<style scoped></style>
