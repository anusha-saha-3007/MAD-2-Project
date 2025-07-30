<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Question, Quiz } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'added', question: Question): void
}>()

const props = defineProps<{
  quiz: Quiz
}>()

type OptionPayload = {
  id: number
  text: string
  is_correct: boolean
}

const text = ref('')
const isMsq = ref(false)
const options = ref<OptionPayload[]>([])

const modal = ref<HTMLDialogElement | null>(null)

onMounted(() => {
  modal.value?.showModal()
  modal.value?.addEventListener('click', (event: MouseEvent) => {
    if (event.target === modal.value) {
      modal.value?.close()
    }
  })
})

const submit = async () => {
  api
    .post('/questions/', {
      text: text.value,
      is_msq: isMsq.value,
      quiz_id: props.quiz.id,
    })
    .then((response) => {
      const question: Question = response.data
      let promises: Promise<void>[] = []
      for (const option of options.value) {
        promises.push(
          api.post('/options/', {
            text: option.text,
            is_correct: option.is_correct,
            question_id: question.id,
          }),
        )
      }
      Promise.allSettled(promises)
        .catch((error) => {
          console.error('Failed to add options:', error?.response?.data)
        })
        .finally(() => {
          api.get(`/questions/${question.id}`).then((response) => {
            const fullQuestion: Question = response.data
            emit('added', fullQuestion)
            emit('close')
          })
        })
    })
    .catch((error) => {
      console.error('Failed to add question:', error?.response?.data)
    })
}

const addOption = () => {
  const emptyOption = {
    id: Math.floor(Math.random() * 10000),
    text: '',
    is_correct: false,
  }
  options.value.push(emptyOption)
}

const removeOption = (id: number) => {
  options.value = options.value.filter((option) => option.id !== id)
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Add Question for {{ quiz.name }}</h1>
    <form @submit.prevent="submit">
      <label>
        Text
        <input v-model="text" type="text" name="text" required />
      </label>
      <label>
        Is Multiple Choice
        <input v-model="isMsq" type="checkbox" name="is_msq" />
      </label>
      <hr />
      <h2>Options</h2>
      <div v-for="option in options" :key="option.id">
        <label>
          Text
          <input
            v-model="option.text"
            type="text"
            placeholder="Enter option text"
            required
          />
        </label>
        <label>
          Is Correct
          <input
            v-model="option.is_correct"
            :type="isMsq ? 'checkbox' : 'radio'"
            :name="isMsq ? option.text.replace(' ', '-') : 'correct-option'"
          />
        </label>
        <button type="button" @click="removeOption(option.id)">Remove</button>
      </div>
      <button type="button" @click="addOption">Add Option</button>
      <hr />
      <button type="submit">Add</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
