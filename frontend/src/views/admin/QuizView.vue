<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import type { Quiz, Question } from '@/types/api'
import api from '@/services/interceptor'

import AddQuestion from '@/components/admin/question/AddQuestion.vue'
import EditQuestion from '@/components/admin/question/EditQuestion.vue'
import DeleteQuestion from '@/components/admin/question/DeleteQuestion.vue'
import ListOptions from '@/components/admin/option/ListOptions.vue'

const route = useRoute()
const quizId = Number(route.params.id)

const quiz = ref<Quiz | null>(null)
const questions = ref<Question[]>([])

const selectedQuestion = ref<Question | null>(null)
const addQuestionModal = ref(false)
const editQuestionModal = ref(false)
const deleteQuestionModal = ref(false)

const fetchQuiz = async () => {
  try {
    const response = await api.get(`/quizzes/${quizId}`)
    quiz.value = response.data
    questions.value = response.data.questions || []
  } catch (error) {
    console.error('Failed to fetch quiz:', error)
  }
}

const addQuestion = () => {
  addQuestionModal.value = true
}

const editQuestion = (question: Question) => {
  selectedQuestion.value = question
  editQuestionModal.value = true
}

const deleteQuestion = (question: Question) => {
  selectedQuestion.value = question
  deleteQuestionModal.value = true
}

const onQuestionAdded = (question: Question) => {
  questions.value.push(question)
  addQuestionModal.value = false
}

const onQuestionEdited = (question: Question) => {
  questions.value = questions.value.map((q) =>
    q.id === question.id ? question : q,
  )
  editQuestionModal.value = false
}

const onQuestionDeleted = () => {
  if (selectedQuestion.value) {
    questions.value = questions.value.filter(
      (q) => q.id !== selectedQuestion.value!.id,
    )
    selectedQuestion.value = null
  }
  deleteQuestionModal.value = false
}

const isQuestionValid = (question: Question): boolean => {
  if (question.options.some((option) => option.is_correct)) {
    return true
  }
  return false
}

onMounted(() => {
  fetchQuiz()
})
</script>

<template>
  <div v-if="quiz">
    <RouterLink :to="{ name: 'chapter', params: { id: quiz.chapter_id } }">
      Back to Chapter
    </RouterLink>
    <h1>{{ quiz.name }} - Questions</h1>
    <p>{{ quiz.description }}</p>
    <button @click="addQuestion">Add Question</button>

    <table v-if="questions.length > 0">
      <thead>
        <tr>
          <th>ID</th>
          <th>Text</th>
          <th>Multiple Select?</th>
          <th>Options</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="question in questions"
          :key="question.id"
          class="question-row"
        >
          <td>{{ question.id }}</td>
          <td>{{ question.text }}</td>
          <td>{{ question.is_msq ? 'Yes' : 'No' }}</td>
          <td class="options-column">
            <ListOptions :question="question" />
          </td>
          <td>
            <span v-if="!isQuestionValid(question)"> Private </span>
            <span v-else> Public </span>
          </td>
          <td>
            <button @click="editQuestion(question)">Edit</button>
            <button @click="deleteQuestion(question)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>
    <AddQuestion
      v-if="addQuestionModal"
      :quiz="quiz"
      @added="onQuestionAdded"
      @close="addQuestionModal = false"
    />
    <EditQuestion
      v-if="editQuestionModal && selectedQuestion"
      :question="selectedQuestion"
      @edited="onQuestionEdited"
      @close="editQuestionModal = false"
    />
    <DeleteQuestion
      v-if="deleteQuestionModal && selectedQuestion"
      :question="selectedQuestion"
      @deleted="onQuestionDeleted"
      @close="deleteQuestionModal = false"
    />
  </div>
  <div v-else>
    <p>Loading Quiz...</p>
  </div>
</template>

<style scoped>
table {
  border-collapse: separate;
  border-spacing: 0 16px;
  text-align: center;
}

.options-column {
  white-space: nowrap;
  min-width: 200px;
  padding: 0 10px;
}
</style>
