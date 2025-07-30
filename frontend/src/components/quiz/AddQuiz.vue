<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Chapter, Quiz } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'added', quiz: Quiz): void
}>()

const props = defineProps<{
  chapter: Chapter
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
})

const submit = async () => {
  api
    .post('/quizzes/', {
      name: name.value,
      description: description.value,
      date: date.value,
      duration: duration.value,
      chapter_id: props.chapter.id,
    })
    .then((response) => {
      const quiz: Quiz = response.data
      emit('added', quiz)
      emit('close')
    })
    .catch((error) => {
      console.error('Failed to add quiz:', error?.response?.data)
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Add Quiz for {{ chapter.name }}</h1>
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
      <button type="submit">Add</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
