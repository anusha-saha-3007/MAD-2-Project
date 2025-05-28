<script setup lang="ts">
import { onMounted } from 'vue'
import type { Subject } from '@/types/quiz'
import { ref } from 'vue'
import { apiClient } from '@/axios'
const subjects = ref<Subject[]>([])

const addSubjectData = ref<Subject>({
  name: '',
  description: '',
})
const editSubjectData = ref<Subject>({
  id: 0,
  name: '',
  description: '',
})

onMounted(() => {
  apiClient
    .get('/subjects/')
    .then((response) => {
      subjects.value = response.data
    })
    .catch((error) => {
      console.error('Error fetching subjects:', error)
    })
})

const addSubject = () => {
  if (!addSubjectData.value.name || !addSubjectData.value.description) {
    return
  }
  apiClient
    .post('/subjects/', addSubjectData.value)
    .then((response) => {
      subjects.value.push(response.data)
      addSubjectData.value.name = ''
      addSubjectData.value.description = ''
    })
    .catch((error) => {
      console.error('Error adding subject:', error)
    })
}

const deleteSubject = (id: number) => {
  apiClient
    .delete(`/subjects/${id}`)
    .then(() => {
      subjects.value = subjects.value.filter((subject) => subject.id !== id)
    })
    .catch((error) => {
      console.error('Error deleting subject:', error)
    })
}
const startEditSubject = (subject: Subject) => {
  editSubjectData.value = { ...subject }
}
const saveEditSubject = () => {
  if (!editSubjectData.value.name || !editSubjectData.value.description) {
    return
  }
  apiClient
    .put(`/subjects/${editSubjectData.value.id}`, editSubjectData.value)
    .then((response) => {
      const index = subjects.value.findIndex((subject) => subject.id === response.data.id)
      if (index !== -1) {
        subjects.value[index] = response.data
      }
      editSubjectData.value.name = ''
      editSubjectData.value.description = ''
    })
    .catch((error) => {
      console.error('Error updating subject:', error)
    })
}
</script>

<template>
  <div>
    <div class="subjects">
      <h2>Subjects</h2>
      <ul>
        <li v-for="subject in subjects" :key="subject.id">
          <h3>{{ subject.name }}</h3>
          <p>{{ subject.description }}</p>
          <button @click="deleteSubject(subject.id)">Delete</button>
          <button @click="startEditSubject(subject)">Edit</button>
          <router-link :to="{ name: 'ChapterView', params: { subjectId: subject.id } }">
            <button>View</button>
          </router-link>
        </li>
      </ul>
    </div>
    <div class="addsubject">
      <h2>Add Subject</h2>
      <form @submit.prevent="addSubject">
        <input type="text" v-model="addSubjectData.name" placeholder="Subject Title" required />
        <textarea
          v-model="addSubjectData.description"
          placeholder="Subject Description"
          required
        ></textarea>
        <button type="submit">Add Subject</button>
      </form>
    </div>
    <div class="editsubject">
      <h2>Edit Subject</h2>
      <form @submit.prevent="saveEditSubject">
        <input type="text" v-model="editSubjectData.name" placeholder="Subject Title" required />
        <textarea
          v-model="editSubjectData.description"
          placeholder="Subject Description"
          required
        ></textarea>
        <button type="submit">Save Changes</button>
      </form>
    </div>
  </div>
</template>

<style></style>
