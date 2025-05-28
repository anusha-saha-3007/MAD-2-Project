<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ref } from 'vue'
import type { Question } from '@/types/quiz'
import { apiClient } from '@/axios'
const route = useRoute()
const quizId = Number(route.params.quizId)
const questions = ref<Question[]>([])
const addQuestionData = ref<Question>({
  quiz_id: quizId,
  question_text: '',
})
const editQuestionData = ref<Question>({
  id: 0,
  quiz_id: quizId,
  question_text: '',
})
onMounted(() => {
  apiClient
    .get(`/questions?quiz_id=${quizId}`)
    .then((response) => {
      questions.value = response.data
      if (questions.value.length === 0) {
        console.warn(`No question found for quiz ID: ${quizId}`)
      }
    })
    .catch((error) => {
      console.error('Error fetching questions:', error)
    })
})
const addQuestion = () => {
  if (!addQuestionData.value.question_text) {
    return
  }

  const payload = {
    quiz_id: quizId,
    question_text: addQuestionData.value.question_text,
  }
  if (addQuestionData.value.quiz_id <= 0) {
    console.error('Invalid quiz ID')
    return
  }
  apiClient
    .post('/questions/', payload)
    .then((response) => {
      questions.value.push(response.data)
      addQuestionData.value.quiz_id = quizId
      addQuestionData.value.question_text = ''
    })
    .catch((error) => {
      console.error('Error adding question:', error)
    })
}
const deleteQuestion = (id: number) => {
  apiClient
    .delete(`/questions/${id}`)
    .then(() => {
      questions.value = questions.value.filter((question) => question.id !== id)
    })
    .catch((error) => {
      console.error('Error deleting question:', error)
    })
}
const startEditQuestion = (question: Question) => {
  editQuestionData.value = { ...question }
}
const saveEditQuestion = () => {
  if (!editQuestionData.value.question_text) {
    return
  }
  const payload = {
    question_text: editQuestionData.value.question_text,
    quiz_id: quizId,
  }
  apiClient
    .put(`/questions/${editQuestionData.value.id}`, payload)
    .then((response) => {
      const index = questions.value.findIndex(
        (question) => question.id === editQuestionData.value.id,
      )
      if (index !== -1) {
        questions.value[index] = response.data
      }
      editQuestionData.value = {
        id: 0,
        quiz_id: quizId,
        question_text: '',
      }
    })
    .catch((error) => {
      console.error('Error updating question:', error)
    })
}
</script>

<template>
  <div>
    <div class="Questions">
      <h2>Questions for Quiz ID: {{ quizId }}</h2>
      <ul>
        <li v-for="question in questions" :key="question.id">
          <h3>{{ question.question_text }}</h3>
          <button @click="deleteQuestion(question.id)">Delete</button>
          <button @click="startEditQuestion(question)">Edit</button>
          <router-link :to="{ name: 'OptionView', params: { questionId: question.id } }">
            <button>View Options</button>
          </router-link>
        </li>
      </ul>
    </div>

    <div class="addQuestion">
      <h2>Add Question</h2>
      <form @submit.prevent="addQuestion">
        <input
          type="text"
          v-model="addQuestionData.question_text"
          placeholder="Question text"
          required
        />

        <button type="submit">Add Question</button>
      </form>
    </div>
    <div class="editquestion">
      <h2>Edit Question</h2>
      <form @submit.prevent="saveEditQuestion">
        <input
          type="text"
          v-model="editQuestionData.question_text"
          placeholder=" Question Text"
          required
        />

        <button type="submit">Save Changes</button>
      </form>
    </div>
  </div>
</template>
