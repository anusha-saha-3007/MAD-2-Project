<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Question } from '@/types/api'
import api from '@/services/interceptor'
import ListOptions from '../option/ListOptions.vue'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'deleted'): void
}>()

const props = defineProps<{
  question: Question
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
    .delete(`/questions/${props.question.id}`)
    .then(() => {
      emit('deleted')
      emit('close')
    })
    .catch((error) => {
      console.error('Failed to edit chapter:', error?.response?.data)
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Delete Question</h1>
    <form @submit.prevent="submit">
      <p>Are you sure you want to delete the question "{{ question.id }}"?</p>
      <blockquote>
        <p>Question: {{ question.text }}</p>
        Options:
        <ListOptions :question="question" />
      </blockquote>
      <button type="submit">Delete</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
