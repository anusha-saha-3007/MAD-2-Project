<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import type { Chapter, Quiz } from '@/types/api'
import api from '@/services/interceptor'

import AddQuiz from '@/components/admin/quiz/AddQuiz.vue'
import EditQuiz from '@/components/admin/quiz/EditQuiz.vue'
import DeleteQuiz from '@/components/admin/quiz/DeleteQuiz.vue'

const route = useRoute()
const chapterId = Number(route.params.id)

const chapter = ref<Chapter | null>(null)
const quizzes = ref<Quiz[]>([])

const selectedQuiz = ref<Quiz | null>(null)
const addQuizModal = ref(false)
const editQuizModal = ref(false)
const deleteQuizModal = ref(false)

const fetchChapter = async () => {
  try {
    const response = await api.get(`/chapters/${chapterId}`)
    chapter.value = response.data
    quizzes.value = response.data.quizzes || []
  } catch (error) {
    console.error('Failed to fetch chapter:', error)
  }
}

const addQuiz = () => {
  addQuizModal.value = true
}

const editQuiz = (quiz: Quiz) => {
  selectedQuiz.value = quiz
  editQuizModal.value = true
}

const deleteQuiz = (quiz: Quiz) => {
  selectedQuiz.value = quiz
  deleteQuizModal.value = true
}

const onQuizAdded = (quiz: Quiz) => {
  quizzes.value.push(quiz)
  addQuizModal.value = false
}

const onQuizEdited = (quiz: Quiz) => {
  quizzes.value = quizzes.value.map((q) => (q.id === quiz.id ? quiz : q))
  editQuizModal.value = false
}

const onQuizDeleted = () => {
  if (selectedQuiz.value) {
    quizzes.value = quizzes.value.filter(
      (q) => q.id !== selectedQuiz.value!.id,
    )
    selectedQuiz.value = null
  }
  deleteQuizModal.value = false
}

onMounted(() => {
  fetchChapter()
})
</script>

<template>
  <div v-if="chapter">
    <RouterLink :to="{ name: 'subject', params: { id: chapter.subject_id } }">
      Back to Subject
    </RouterLink>
    <h1>{{ chapter.name }} - Quizzes</h1>
    <p>{{ chapter.description }}</p>
    <button @click="addQuiz">Add Quiz</button>

    <table v-if="quizzes.length > 0">
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Description</th>
          <th>Quiz Date</th>
          <th>Duration</th>
          <th>Questions</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="quiz in quizzes" :key="quiz.id">
          <td>{{ quiz.id }}</td>
          <td>{{ quiz.name }}</td>
          <td>{{ quiz.description }}</td>
          <td>{{ quiz.date }}</td>
          <td>{{ quiz.duration }} minutes</td>
          <td>{{ quiz.questions.length }}</td>
          <td>
            <RouterLink :to="{ name: 'quiz', params: { id: quiz.id } }">
              View
            </RouterLink>
            <button @click="editQuiz(quiz)">Edit</button>
            <button @click="deleteQuiz(quiz)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>

    <AddQuiz
      v-if="addQuizModal"
      :chapter="chapter"
      @close="addQuizModal = false"
      @added="onQuizAdded"
    />
    <EditQuiz
      v-if="editQuizModal && selectedQuiz"
      :quiz="selectedQuiz"
      @close="editQuizModal = false"
      @edited="onQuizEdited"
    />
    <DeleteQuiz
      v-if="deleteQuizModal && selectedQuiz"
      :quiz="selectedQuiz"
      @close="deleteQuizModal = false"
      @deleted="onQuizDeleted"
    />
  </div>
  <div v-else>
    <p>Loading Chapter...</p>
  </div>
</template>

<style scoped></style>
