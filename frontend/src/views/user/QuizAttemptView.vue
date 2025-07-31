<script setup lang="ts">
import router from '@/router'
import api from '@/services/interceptor'
import type { Option, Question, Quiz } from '@/types/api'
import { isQuizValid } from '@/utils/quiz'
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const quizId = route.params.id

const quiz = ref<Quiz | null>(null)
const questions = ref<QuestionAttempt[]>([])

const secondsLeft = ref(0)
const timeLeft = computed(() => {
  const minutes = Math.floor(secondsLeft.value / 60)
  const seconds = secondsLeft.value % 60
  return `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`
})
const over = computed(() => secondsLeft.value <= 0)

setInterval(() => {
  if (secondsLeft.value > 0) {
    secondsLeft.value -= 1
  }
}, 1000)

const fetchQuiz = async () => {
  const response = await api.get(`/quizzes/${quizId}`)
  quiz.value = (await response.data) as Quiz
  secondsLeft.value = quiz.value.duration * 60
  for (const question of quiz.value.questions) {
    const options: OptionAttempt[] = question.options.map((option) => ({
      ...option,
      is_selected: false,
    }))
    const questionAttempt: QuestionAttempt = {
      ...question,
      options,
    }
    questions.value.push(questionAttempt)
  }
}

type OptionAttempt = Omit<Option, 'is_correct'> & {
  is_selected: boolean
}

type QuestionAttempt = Omit<Question, 'options'> & {
  options: OptionAttempt[]
}

const deselectOptions = (question: QuestionAttempt) => {
  question.options.forEach((option) => (option.is_selected = false))
}

const selectOption = (question: QuestionAttempt, option: OptionAttempt) => {
  if (question.is_msq) {
    option.is_selected = !option.is_selected
  } else {
    deselectOptions(question)
    option.is_selected = true
  }
}

const submitQuiz = (quiz: Quiz) => {
  const selectedOptions: OptionAttempt[] = questions.value.flatMap((q) =>
    q.options.filter((opt) => opt.is_selected),
  )

  api
    .post(`/submission/`, {
      quiz_id: quiz.id,
      submissions: selectedOptions.map((opt) => ({
        option_id: opt.id,
      })),
    })
    .then(() => {
      router.push({ name: 'attempt-list' })
    })
    .catch((error) => {
      console.error('Failed to submit quiz:', error)
    })
}

onMounted(() => {
  fetchQuiz()
})
</script>

<template>
  <div v-if="quiz">
    <h1>{{ quiz.name }}</h1>
    <p>{{ quiz.description }}</p>
    <p>Date: {{ quiz.date }}</p>
    <p>Duration: {{ quiz.duration }} minutes</p>
    <hr />
    <div v-if="isQuizValid(quiz)" class="questions">
      <div class="time-left">
        <p>Time Left: {{ timeLeft }}</p>
      </div>
      <hr />
      <h2>Questions</h2>
      <div v-for="question in questions" :key="question.id" class="question">
        <h3>{{ question.text }}</h3>
        <div class="options">
          <div
            v-for="option in question.options"
            :key="option.id"
            class="option"
          >
            <label>
              <input
                :type="question.is_msq ? 'checkbox' : 'radio'"
                :checked="option.is_selected"
                :disabled="over"
                @click="selectOption(question, option)"
              />
              {{ option.text }}
            </label>
          </div>
          <button :disabled="over" @click="deselectOptions(question)">
            Deselect All
          </button>
        </div>
      </div>
      <button :disabled="over" @click="submitQuiz(quiz)">Submit Quiz</button>
    </div>
    <div v-else>The quiz is not available to be taken today.</div>
  </div>
  <div v-else>
    <p>Loading quiz...</p>
  </div>
</template>

<style scoped>
.options {
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: start;
  gap: 16px;
}
</style>
