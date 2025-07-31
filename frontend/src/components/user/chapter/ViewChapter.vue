<script setup lang="ts">
import type { Chapter } from '@/types/api'
import ViewQuiz from '../quiz/ViewQuiz.vue'
import { computed } from 'vue'
import { isQuizValid } from '@/utils/quiz'

const props = defineProps<{
  chapter: Chapter
}>()

const quizzes = computed(() => {
  return props.chapter.quizzes.filter((quiz) => isQuizValid(quiz))
})
</script>

<template>
  <div>
    <h2>{{ chapter.name }}</h2>
    <p>{{ chapter.description }}</p>
    <div class="quizzes" v-if="quizzes.length > 0">
      <ViewQuiz
        v-for="quiz in quizzes"
        :key="quiz.id"
        :quiz="quiz"
        class="quiz"
      />
    </div>
    <p v-else>No quizzes available for this chapter.</p>
  </div>
</template>

<style scoped></style>
