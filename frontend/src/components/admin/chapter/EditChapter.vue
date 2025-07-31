<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Chapter } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'edited', chapter: Chapter): void
}>()

const props = defineProps<{
  chapter: Chapter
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
  name.value = props.chapter.name
  description.value = props.chapter.description
})

const submit = async () => {
  api
    .put(`/chapters/${props.chapter.id}`, {
      name: name.value,
      description: description.value,
      subject_id: props.chapter.subject_id,
    })
    .then((response) => {
      const chapter: Chapter = response.data
      emit('edited', chapter)
      emit('close')
    })
    .catch((error) => {
      console.error('Failed to edit chapter:', error?.response?.data)
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Edit Chapter</h1>
    <form @submit.prevent="submit">
      <label>
        Name
        <input v-model="name" type="text" name="name" required />
      </label>
      <label>
        Description
        <input v-model="description" type="text" name="description" required />
      </label>
      <button type="submit">Edit</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
