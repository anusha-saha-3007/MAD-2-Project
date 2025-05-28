<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ref } from 'vue'
import type { Chapter } from '@/types/quiz'
import { apiClient } from '@/axios'
const route = useRoute()
const subjectId = Number(route.params.subjectId)
const chapters = ref<Chapter[]>([])
const addChapterData = ref<Chapter>({
  subjectId: 0,
  name: '',
  description: '',
})
const editChapterData = ref<Chapter>({
  id: 0,
  subjectId: 0,
  name: '',
  description: '',
})
onMounted(() => {
  apiClient
    .get('/chapters/')
    .then((response) => {
      chapters.value = response.data.filter((chapter: Chapter) => chapter.subject_id === subjectId)
      if (chapters.value.length === 0) {
        console.warn(`No chapters found for subject ID: ${subjectId}`)
      }
    })
    .catch((error) => {
      console.error('Error fetching chapters:', error)
    })
})
const addChapter = () => {
  if (!addChapterData.value.name || !addChapterData.value.description) {
    return
  }

  addChapterData.value.subjectId = subjectId

  const payload = {
    ...addChapterData.value,
    subject_id: subjectId, // Ensure the subject ID is set correctly
  }
  if (addChapterData.value.subjectId <= 0) {
    console.error('Invalid subject ID')
    return
  }
  apiClient
    .post('/chapters/', payload)
    .then((response) => {
      chapters.value.push(response.data)
      addChapterData.value.subjectId = subjectId
      addChapterData.value.name = ''
      addChapterData.value.description = ''
    })
    .catch((error) => {
      console.error('Error adding chapter:', error)
    })
}
const deleteChapter = (id: number) => {
  apiClient
    .delete(`/chapters/${id}`)
    .then(() => {
      chapters.value = chapters.value.filter((chapter) => chapter.id !== id)
    })
    .catch((error) => {
      console.error('Error deleting chapter:', error)
    })
}
const startEditChapter = (chapter: Chapter) => {
  editChapterData.value = { ...chapter }
}
const saveEditChapter = () => {
  if (!editChapterData.value.name || !editChapterData.value.description) {
    return
  }
  apiClient
    .put(`/chapters/${editChapterData.value.id}`, editChapterData.value)
    .then((response) => {
      const index = chapters.value.findIndex((chapter) => chapter.id === editChapterData.value.id)
      if (index !== -1) {
        chapters.value[index] = response.data
      }
      editChapterData.value = { id: 0, subjectId: 0, name: '', description: '' }
    })
    .catch((error) => {
      console.error('Error updating chapter:', error)
    })
}
</script>

<template>
  <div>
    <div class="Chapters">
      <h2>Chapters for Subject ID: {{ subjectId }}</h2>
      <ul>
        <li v-for="chapter in chapters" :key="chapter.id">
          <h3>{{ chapter.name }}</h3>
          <p>{{ chapter.description }}</p>
          <button @click="deleteChapter(chapter.id)">Delete</button>
          <button @click="startEditChapter(chapter)">Edit</button>
          <router-link :to="{ name: 'QuizView', params: { chapterId: chapter.id } }">
            <button>View</button>
          </router-link>
        </li>
      </ul>
    </div>

    <div class="addChapter">
      <h2>Add Chapter</h2>
      <form @submit.prevent="addChapter">
        <input type="text" v-model="addChapterData.name" placeholder="Chapter Title" required />
        <textarea
          v-model="addChapterData.description"
          placeholder="Chapter Description"
          required
        ></textarea>
        <button type="submit">Add Chapter</button>
      </form>
    </div>
    <div class="editchapter">
      <h2>Edit Chapter</h2>
      <form @submit.prevent="saveEditChapter">
        <input type="text" v-model="editChapterData.name" placeholder="Chapter Title" required />
        <textarea
          v-model="editChapterData.description"
          placeholder="Chapter Description"
          required
        ></textarea>
        <button type="submit">Save Changes</button>
      </form>
    </div>
  </div>
</template>
