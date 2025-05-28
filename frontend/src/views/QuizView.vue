<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ref } from 'vue'
import type { Quiz } from '@/types/quiz'
import { apiClient } from '@/axios'
const route = useRoute()
const chapterId = Number(route.params.chapterId)
const quizzes = ref<Quiz[]>([])
const addQuizData = ref<Quiz>({
  chapter_id: chapterId,
  title: '',
  description: '',
  date_of_quiz: '',
  duration: 0,
})
const editQuizData = ref<Quiz>({
  id: 0,
  chapter_id: chapterId,
  title: '',
  description: '',
  date_of_quiz: '',
  duration: 0,
})
onMounted(() => {
  apiClient
    .get(`/quizzes?chapter_id=${chapterId}`)
    .then((response) => {
      quizzes.value = response.data
      if (quizzes.value.length === 0) {
        console.warn(`No quiz found for chapter ID: ${chapterId}`)
      }
    })
    .catch((error) => {
      console.error('Error fetching quizzes:', error)
    })
})
const addQuiz = () => {
  if (
    !addQuizData.value.title ||
    !addQuizData.value.description ||
    !addQuizData.value.date_of_quiz ||
    !addQuizData.value.duration
  ) {
    return
  }

  const payload = {
    title: addQuizData.value.title,
    description: addQuizData.value.description,
    date_of_quiz: addQuizData.value.date_of_quiz,
    duration: addQuizData.value.duration,
    chapter_id: chapterId,
  }
  if (addQuizData.value.chapter_id <= 0) {
    console.error('Invalid chapter ID')
    return
  }
  apiClient
    .post('/quizzes/', payload)
    .then((response) => {
      quizzes.value.push(response.data)
      addQuizData.value.chapter_id = chapterId
      addQuizData.value.title = ''
      addQuizData.value.description = ''
      addQuizData.value.date_of_quiz = ''
      addQuizData.value.duration = 0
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
const startEditQuiz = (quiz: Quiz) => {
  editQuizData.value = { ...quiz }
}
const saveEditQuiz = () => {
  if (
    !editQuizData.value.title ||
    !editQuizData.value.description ||
    !editQuizData.value.date_of_quiz ||
    !editQuizData.value.duration
  ) {
    return
  }
  const payload = {
    title: editQuizData.value.title,
    description: editQuizData.value.description,
    date_of_quiz: editQuizData.value.date_of_quiz,
    duration: editQuizData.value.duration,
    chapter_id: chapterId,
  }
  apiClient
    .put(`/quizzes/${editQuizData.value.id}`, payload)
    .then((response) => {
      const index = quizzes.value.findIndex((quiz) => quiz.id === editQuizData.value.id)
      if (index !== -1) {
        quizzes.value[index] = response.data
      }
      editQuizData.value = {
        id: 0,
        chapter_id: chapterId,
        title: '',
        description: '',
        date_of_quiz: '',
        duration: 0,
      }
    })
    .catch((error) => {
      console.error('Error updating quiz:', error)
    })
}
</script>

<template>
  <div>
    <div class="Quizzes">
      <h2>Quizzes for Chapter ID: {{ chapterId }}</h2>
      <ul>
        <li v-for="quiz in quizzes" :key="quiz.id">
          <h3>{{ quiz.title }}</h3>
          <p>{{ quiz.description }}</p>
          <p>Date: {{ quiz.date_of_quiz }}</p>
          <p>Duration: {{ quiz.duration }} minutes</p>
          <button @click="deleteQuiz(quiz.id)">Delete</button>
          <button @click="startEditQuiz(quiz)">Edit</button>
          <router-link :to="{ name: 'QuestionView', params: { quizId: quiz.id } }">
            <button>View Questions</button>
          </router-link>
        </li>
      </ul>
    </div>

    <div class="addQuiz">
      <h2>Add Quiz</h2>
      <form @submit.prevent="addQuiz">
        <input type="text" v-model="addQuizData.title" placeholder="Quiz Title" required />
        <textarea
          v-model="addQuizData.description"
          placeholder="Quiz Description"
          required
        ></textarea>
        <input type="date" v-model="addQuizData.date_of_quiz" required />
        <input
          type="number"
          v-model="addQuizData.duration"
          placeholder="Duration (minutes)"
          required
        />
        <button type="submit">Add Quiz</button>
      </form>
    </div>
    <div class="editquiz">
      <h2>Edit Quiz</h2>
      <form @submit.prevent="saveEditQuiz">
        <input type="text" v-model="editQuizData.title" placeholder="Quiz Title" required />
        <textarea
          v-model="editQuizData.description"
          placeholder="Quiz Description"
          required
        ></textarea>
        <input type="date" v-model="editQuizData.date_of_quiz" required />
        <input
          type="number"
          v-model="editQuizData.duration"
          placeholder="Duration (minutes)"
          required
        />
        <button type="submit">Save Changes</button>
      </form>
    </div>
  </div>
</template>
