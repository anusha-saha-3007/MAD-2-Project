<script setup lang="ts">
import api from '@/services/interceptor'
import type { Chapter, Subject } from '@/types/api'
import { ref, watch } from 'vue'

import ViewSubject from '@/components/user/subject/ViewSubject.vue'
import ViewChapter from '@/components/user/chapter/ViewChapter.vue'
import type { ChapterQuery, SubjectQuery } from '@/types/query'
import SubjectView from '../admin/SubjectView.vue'

const query = ref({
  name: '',
  description: '',
})

let debounceId: number | null = null

const models = ref([
  {
    name: 'Subjects',
    endpoint: '/subjects/',
    results: [] as Subject[],
    selected: true,
  },
  {
    name: 'Chapters',
    endpoint: '/chapters/',
    results: [] as Chapter[],
    selected: false,
  },
])

const selectModel = (modelName: string) => {
  models.value.forEach((model) => {
    model.selected = model.name === modelName
  })
}

const search = () => {
  console.log('Searching with query:', query.value)

  const params: SubjectQuery | ChapterQuery = {}
  if (query.value.name.trim().length > 0) {
    params['name'] = query.value.name
  }
  if (query.value.description.trim().length > 0) {
    params['description'] = query.value.description
  }
  const model = models.value.find((model) => model.selected)
  if (!model) return
  const endpoint = model.endpoint
  api
    .get(endpoint, {
      params,
    })
    .then((response) => {
      model.results = response.data
    })
    .catch((error) => {
      console.error('Search failed:', error)
    })
}

watch(
  query,
  () => {
    if (debounceId !== null) {
      clearTimeout(debounceId)
    }
    debounceId = setTimeout(() => {
      search()
    }, 300)
  },
  { deep: true },
)
</script>

<template>
  <div class="search-bar">
    <h1>Search</h1>
    <div class="models">
      <label v-for="model in models" :key="model.name">
        <input
          type="radio"
          :checked="model.selected"
          @click="selectModel(model.name)"
        />
        {{ model.name }}
      </label>
    </div>
    <input v-model="query.name" type="text" placeholder="Name" />
    <input v-model="query.description" type="text" placeholder="Description" />
  </div>
  <div class="results">
    <div v-for="model in models" :key="model.name" class="model-results">
      <div v-if="model.selected">
        <h2>{{ model.name }}</h2>
        <div v-if="model.results.length">
          <div v-for="result in model.results" :key="result.id" class="result">
            <ViewSubject
              v-if="model.name === 'Subjects' && 'chapters' in result"
              :subject="result"
            />
            <ViewChapter
              v-else-if="
                model.name === 'Chapters' &&
                'subject_id' in result &&
                'quizzes' in result
              "
              :chapter="result"
            />
          </div>
        </div>
        <p v-else>No results found.</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.models {
  display: flex;
  gap: 10px;
}
</style>
