<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Subject } from '@/types/api'
import api from '@/services/interceptor'

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'edited', subject: Subject): void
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
  name.value = props.subject.name
  description.value = props.subject.description
})

const submit = async () => {
  api
    .put(`/subjects/${props.subject.id}`, {
      name: name.value,
      description: description.value,
    })
    .then((response) => {
      const subject: Subject = response.data
      emit('edited', subject)
      emit('close')
    })
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Edit Subject</h1>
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
