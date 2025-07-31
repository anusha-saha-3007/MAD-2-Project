<script setup lang="ts">
import api from '@/services/interceptor'
import type { Subject } from '@/types/api'
import { onMounted, ref } from 'vue'

import ViewSubject from '@/components/user/subject/ViewSubject.vue'

const subjects = ref<Subject[]>([])

const fetchSubjects = async () => {
  api
    .get('/subjects/')
    .then((response) => {
      subjects.value = response.data
    })
    .catch((error) => {
      console.error('Failed to fetch subjects:', error)
    })
}

onMounted(() => {
  fetchSubjects()
})
</script>

<template>
  <h1>Home</h1>
  <div v-if="subjects.length" class="subjects">
    <h2>Subjects</h2>
    <ViewSubject
      v-for="subject in subjects"
      :key="subject.id"
      :subject="subject"
    />
  </div>
</template>

<style scoped></style>
