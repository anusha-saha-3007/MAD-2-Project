<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Quiz } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'edited', quiz: Quiz): void
}>()

const props = defineProps<{
  quiz: Quiz
}>()

const name = ref('')
const description = ref('')
const date = ref('')
const duration = ref(0)

const modal = ref<HTMLDialogElement | null>(null)

onMounted(() => {
  modal.value?.showModal()
  modal.value?.addEventListener('click', (event: MouseEvent) => {
    if (event.target === modal.value) {
      modal.value?.close()
    }
  })
  name.value = props.quiz.name
  description.value = props.quiz.description
  date.value = props.quiz.date
  duration.value = props.quiz.duration
})

const submit = async () => {
  api
    .put(`/quizzes/${props.quiz.id}`, {
      name: name.value,
      description: description.value,
      date: date.value,
      duration: duration.value,
      chapter_id: props.quiz.chapter_id,
    })
    .then((response) => {
      const quiz: Quiz = response.data
      emit('edited', quiz)
      emit('close')
    })
    .catch((error) => {
      console.error('Failed to edit quiz:', error?.response?.data)
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Edit Quiz</h1>
    <form @submit.prevent="submit">
      <label>
        Name
        <input v-model="name" type="text" name="name" required />
      </label>
      <label>
        Description
        <input v-model="description" type="text" name="description" required />
      </label>
      <label for="date">
        Date
        <input v-model="date" type="date" name="date" required />
      </label>
      <label for="duration">
        Duration (minutes)
        <input v-model="duration" type="number" name="duration" required />
      </label>
      <button type="submit">Edit</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
