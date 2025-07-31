<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Chapter, Subject } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'added', chapter: Chapter): void
}>()

const props = defineProps<{
  subject: Subject
}>()

const name = ref('')
const description = ref('')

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
    .post('/chapters/', {
      name: name.value,
      description: description.value,
      subject_id: props.subject.id,
    })
    .then((response) => {
      const chapter: Chapter = response.data
      emit('added', chapter)
      emit('close')
    })
    .catch((error) => {
      console.error('Failed to add chapter:', error?.response?.data)
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Add Chapter for {{ subject.name }}</h1>
    <form @submit.prevent="submit">
      <label>
        Name
        <input v-model="name" type="text" name="name" required />
      </label>
      <label>
        Description
        <input v-model="description" type="text" name="description" required />
      </label>
      <button type="submit">Add</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
