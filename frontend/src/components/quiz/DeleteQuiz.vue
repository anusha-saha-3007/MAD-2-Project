<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Quiz } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'deleted'): void
}>()

const props = defineProps<{
  quiz: Quiz
}>()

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
    .delete(`/quizzes/${props.quiz.id}`)
    .then(() => {
      emit('deleted')
      emit('close')
    })
    .catch((error) => {
      console.error('Failed to delete quiz:', error?.response?.data)
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Delete Quiz</h1>
    <form @submit.prevent="submit">
      <p>Are you sure you want to delete the quiz "{{ quiz.name }}"?</p>
      <button type="submit">Delete</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
