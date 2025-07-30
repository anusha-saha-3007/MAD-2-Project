<script setup lang="ts">
import { ref, onMounted } from 'vue'
import type { Question, Option } from '@/types/api'
import api from '@/services/interceptor'

const props = defineProps<{
  question: Question
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'edited', question: Question): void
}>()

type EditableOption = {
  id: number
  text: string
  is_correct: boolean
  existing: boolean
  markedForDelete: boolean
}

const text = ref(props.question.text)
const isMsq = ref(props.question.is_msq)
const options = ref<EditableOption[]>([])

const modal = ref<HTMLDialogElement | null>(null)

onMounted(() => {
  modal.value?.showModal()
  modal.value?.addEventListener('click', (event: MouseEvent) => {
    if (event.target === modal.value) {
      modal.value?.close()
    }
  })

  // Convert incoming options to EditableOption format
  options.value = props.question.options.map((opt: Option) => ({
    id: opt.id,
    text: opt.text,
    is_correct: false,
    existing: true,
    markedForDelete: false,
  }))
})

const addOption = () => {
  const newOption: EditableOption = {
    id: Math.floor(Math.random() * 100000),
    text: '',
    is_correct: false,
    existing: false,
    markedForDelete: false,
  }
  options.value.push(newOption)
}

const removeOption = (id: number) => {
  const idx = options.value.findIndex((o) => o.id === id)
  if (idx !== -1) {
    if (options.value[idx].existing) {
      // Toggle delete flag
      options.value[idx].markedForDelete = !options.value[idx].markedForDelete
    } else {
      // Remove from array
      options.value.splice(idx, 1)
    }
  }
}

const submit = async () => {
  const updateQuestion = api.put(`/questions/${props.question.id}`, {
    text: text.value,
    is_msq: isMsq.value,
    quiz_id: props.question.quiz_id,
  })

  const optionOps = options.value.map((option) => {
    if (option.existing) {
      if (option.markedForDelete) {
        return api.delete(`/options/${option.id}`)
      } else {
        return api.put(`/options/${option.id}`, {
          text: option.text,
          is_correct: option.is_correct,
          question_id: props.question.id,
        })
      }
    } else if (!option.markedForDelete) {
      return api.post('/options/', {
        text: option.text,
        is_correct: option.is_correct,
        question_id: props.question.id,
      })
    }
  })

  await Promise.allSettled([updateQuestion, ...optionOps])
  const updated = await api.get(`/questions/${props.question.id}`)
  emit('edited', updated.data as Question)
  emit('close')
}
</script>

<template>
  <dialog ref="modal" @close="$emit('close')">
    <h1>Edit Question</h1>
    <form @submit.prevent="submit">
      <label>
        Text
        <input v-model="text" type="text" required />
      </label>

      <label>
        Is Multiple Choice
        <input v-model="isMsq" type="checkbox" />
      </label>

      <hr />
      <h2>Options</h2>
      <div v-for="option in options" :key="option.id">
        <label>
          Text
          <input
            v-model="option.text"
            type="text"
            required
            :disabled="option.markedForDelete"
          />
        </label>

        <label>
          Is Correct
          <input
            v-model="option.is_correct"
            :disabled="option.markedForDelete"
            :type="isMsq ? 'checkbox' : 'radio'"
            :name="isMsq ? option.text : 'correct-option'"
            :checked="option.is_correct"
          />
        </label>

        <button type="button" @click="removeOption(option.id)">
          {{
            option.existing
              ? option.markedForDelete
                ? 'Undo Delete'
                : 'Delete'
              : 'Remove'
          }}
        </button>
      </div>

      <button type="button" @click="addOption">Add Option</button>
      <hr />
      <button type="submit">Save Changes</button>
      <button type="button" @click="$emit('close')">Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>
@import url('@/assets/modal.css');
</style>
