<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import type { Chapter, Subject } from '@/types/api'
import api from '@/services/interceptor'

import AddChapter from '@/components/admin/chapter/AddChapter.vue'
import EditChapter from '@/components/admin/chapter/EditChapter.vue'
import DeleteChapter from '@/components/admin/chapter/DeleteChapter.vue'

const route = useRoute()
const subjectId = Number(route.params.id)

const subject = ref<Subject | null>(null)
const chapters = ref<Chapter[]>([])

const selectedChapter = ref<Chapter | null>(null)
const addChapterModal = ref(false)
const editChapterModal = ref(false)
const deleteChapterModal = ref(false)

const fetchSubject = async () => {
  try {
    const response = await api.get(`/subjects/${subjectId}`)
    subject.value = response.data
    chapters.value = response.data.chapters || []
  } catch (error) {
    console.error('Failed to fetch subject:', error)
  }
}

const addChapter = () => {
  addChapterModal.value = true
}

const editChapter = (chapter: Chapter) => {
  selectedChapter.value = chapter
  editChapterModal.value = true
}

const deleteChapter = (chapter: Chapter) => {
  selectedChapter.value = chapter
  deleteChapterModal.value = true
}

const onChapterAdded = (chapter: Chapter) => {
  chapters.value.push(chapter)
  addChapterModal.value = false
}

const onChapterEdited = (chapter: Chapter) => {
  chapters.value = chapters.value.map((c) =>
    c.id === chapter.id ? chapter : c,
  )
  editChapterModal.value = false
}

const onChapterDeleted = () => {
  if (selectedChapter.value) {
    chapters.value = chapters.value.filter(
      (c) => c.id !== selectedChapter.value!.id,
    )
    selectedChapter.value = null
  }
  deleteChapterModal.value = false
}

onMounted(() => {
  fetchSubject()
})
</script>

<template>
  <div v-if="subject">
    <RouterLink :to="{ name: 'admin' }"> Back to Subjects </RouterLink>
    <h1>{{ subject.name }} - Chapters</h1>
    <p>{{ subject.description }}</p>
    <button @click="addChapter">Add Chapter</button>

    <table v-if="chapters.length > 0">
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Description</th>
          <th>Quizzes</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="chapter in chapters" :key="chapter.id">
          <td>{{ chapter.id }}</td>
          <td>{{ chapter.name }}</td>
          <td>{{ chapter.description }}</td>
          <td>{{ chapter.quizzes.length }}</td>
          <td>
            <RouterLink :to="{ name: 'chapter', params: { id: chapter.id } }">
              View
            </RouterLink>
            <button @click="editChapter(chapter)">Edit</button>
            <button @click="deleteChapter(chapter)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>

    <AddChapter
      v-if="addChapterModal"
      :subject="subject"
      @close="addChapterModal = false"
      @added="onChapterAdded"
    />
    <EditChapter
      v-if="editChapterModal && selectedChapter"
      :chapter="selectedChapter"
      @close="editChapterModal = false"
      @edited="onChapterEdited"
    />
    <DeleteChapter
      v-if="deleteChapterModal && selectedChapter"
      :chapter="selectedChapter"
      @close="deleteChapterModal = false"
      @deleted="onChapterDeleted"
    />
  </div>
  <div v-else>
    <p>Loading Subject...</p>
  </div>
</template>

<style scoped></style>
