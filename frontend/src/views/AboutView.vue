<script setup lang="ts">
import { useCounterStore } from '@/stores/counter'
import { onMounted } from 'vue'
import type { Quiz } from '@/types/quiz'
import { ref } from 'vue'
import { apiClient } from '@/axios'

const quizzes = ref<Quiz[]>([])

const addQuizData = ref<Quiz>({
  title: '',
  description: '',
})

onMounted(() => {
  apiClient
    .get('/quizzes/')
    .then((response) => {
      quizzes.value = response.data
    })
    .catch((error) => {
      console.error('Error fetching quizzes:', error)
    })
})

const addQuiz = () => {
  if (!addQuizData.value.title || !addQuizData.value.description) {
    return
  }
  apiClient
    .post('/quizzes/', addQuizData.value)
    .then((response) => {
      quizzes.value.push(response.data)
      addQuizData.value = { title: '', description: '' }
    })
    .catch((error) => {
      console.error('Error adding quiz:', error)
    })
}

const deleteQuiz = (id: number) => {
  apiClient
    .delete(`/quizzes/${id}`)
    .then(() => {
      quizzes.value = quizzes.value.filter((quiz) => quiz.id !== id)
    })
    .catch((error) => {
      console.error('Error deleting quiz:', error)
    })
}
</script>

<template>
  <div class="about">
    <h1>Quizzes</h1>
    <button
      @click="
        () => {
          const counterStore = useCounterStore()
          counterStore.increment()
        }
      "
      class="btn btn-primary"
      type="button"
    >
      Increment
    </button>
    <p>
      The counter is
      <strong>{{ useCounterStore().count }}</strong>
    </p>
    <p>
      The double counter is
      <strong>{{ useCounterStore().doubleCount }}</strong>
    </p>
    <div class="quizzes">
      <h2>Quizzes</h2>
      <ul>
        <li v-for="quiz in quizzes" :key="quiz.id">
          <h3>{{ quiz.title }}</h3>
          <p>{{ quiz.description }}</p>
          <button @click="deleteQuiz(quiz.id)">Delete</button>
        </li>
      </ul>
    </div>
    <div class="addquiz">
      <h2>Add Quiz</h2>
      <form @submit.prevent="addQuiz">
        <input type="text" v-model="addQuizData.title" placeholder="Quiz Title" required />
        <textarea
          v-model="addQuizData.description"
          placeholder="Quiz Description"
          required
        ></textarea>
        <button type="submit">Add Quiz</button>
      </form>
    </div>
  </div>
</template>

<style></style>
