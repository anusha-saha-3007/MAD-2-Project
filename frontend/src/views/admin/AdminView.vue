<script setup lang="ts">
import { onMounted, ref } from 'vue'
import type { Subject } from '@/types/api'
import api from '@/services/interceptor'
import AddSubject from '@/components/admin/subject/AddSubject.vue'
import DeleteSubject from '@/components/admin/subject/DeleteSubject.vue'
import EditSubject from '@/components/admin/subject/EditSubject.vue'

const subjects = ref<Subject[]>([])
const subjectSelected = ref<Subject | null>(null)
const addSubjectModal = ref(false)
const deleteSubjectModal = ref(false)
const editSubjectModal = ref(false)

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

const editSubject = (subject: Subject) => {
  subjectSelected.value = subject
  editSubjectModal.value = true
}

const deleteSubject = (subject: Subject) => {
  subjectSelected.value = subject
  deleteSubjectModal.value = true
}

const onSubjectAdded = (subject: Subject) => {
  subjects.value.push(subject)
}

const onSubjectDeleted = () => {
  if (subjectSelected.value) {
    subjects.value = subjects.value.filter(
      (s) => s.id !== subjectSelected.value!.id,
    )
    subjectSelected.value = null
  }
  deleteSubjectModal.value = false
}

const onSubjectEdited = (subject: Subject) => {
  subjects.value = subjects.value.map((s) =>
    s.id === subject.id ? subject : s,
  )
  editSubjectModal.value = false
}

onMounted(() => {
  fetchSubjects()
})
</script>

<template>
  <h1>Admin Dashboard</h1>
  <button @click="addSubjectModal = true">Add</button>
  <table>
    <thead>
      <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Description</th>
        <th>Chapters</th>
        <th>Actions</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="subject in subjects" :key="subject.id">
        <td>{{ subject.id }}</td>
        <td>{{ subject.name }}</td>
        <td>{{ subject.description }}</td>
        <td>{{ subject.chapters.length }}</td>
        <td>
          <RouterLink :to="`/subject/${subject.id}`"> View </RouterLink>
          <button @click="editSubject(subject)">Edit</button>
          <button @click="deleteSubject(subject)">Delete</button>
        </td>
      </tr>
    </tbody>
  </table>
  <AddSubject
    v-if="addSubjectModal"
    @close="addSubjectModal = false"
    @added="onSubjectAdded"
  />
  <DeleteSubject
    v-if="deleteSubjectModal && subjectSelected"
    :subject="subjectSelected"
    @close="deleteSubjectModal = false"
    @deleted="onSubjectDeleted"
  />
  <EditSubject
    v-if="editSubjectModal && subjectSelected"
    :subject="subjectSelected"
    @close="editSubjectModal = false"
    @edited="onSubjectEdited"
  />
</template>

<style scoped></style>
