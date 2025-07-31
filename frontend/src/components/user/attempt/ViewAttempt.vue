<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Attempt, Quiz } from '@/types/api'
import api from '@/services/interceptor'

const props = defineProps<{
  attempt: Attempt
}>()

const quiz = ref<Quiz | null>(null)

const fetchQuiz = async (quizId: number) => {
  try {
    const response = await api.get(`/quizzes/${quizId}`)
    quiz.value = response.data
  } catch (error) {
    console.error('Failed to fetch quiz:', error)
  }
}

const isOptionSelected = (optionId: number) => {
  return props.attempt.submissions.some((opt) => opt.option_id === optionId)
}

const modal = ref<HTMLDialogElement | null>(null)

onMounted(() => {
  if (props.attempt.quiz_id) {
    fetchQuiz(props.attempt.quiz_id)
  }
  modal.value?.showModal()
  modal.value?.addEventListener('click', (event: MouseEvent) => {
    if (event.target === modal.value) {
      modal.value?.close()
    }
  })
})
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Attempt Details</h1>
    <p>Quiz ID: {{ attempt.quiz_id }}</p>
    <p>Score: {{ attempt.score }}</p>
    <p>Date: {{ attempt.timestamp }}</p>

    <hr />
    <div v-if="quiz">
      <h2>Quiz: {{ quiz.name }}</h2>
      <p>{{ quiz.description }}</p>
      <p>Duration: {{ quiz.duration }} minutes</p>

      <div class="questions">
        <div v-for="question in quiz.questions" :key="question.id">
          <h3>{{ question.text }}</h3>
          <div v-for="option in question.options" :key="option.id">
            <label
              :class="{
                selected: isOptionSelected(option.id),
                'not-selected': !isOptionSelected(option.id),
                correct: option.is_correct,
                incorrect: !option.is_correct,
              }"
            >
              <input
                type="checkbox"
                :checked="isOptionSelected(option.id)"
                disabled
              />
              {{ option.text }}
            </label>
          </div>
        </div>
      </div>
    </div>

    <button @click="$emit('close')">Close</button>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');

.selected.correct {
  color: green;
}
.selected.incorrect {
  color: red;
}
.not-selected.correct {
  color: orange;
}
.not-selected.incorrect {
  color: gray;
}
</style>
