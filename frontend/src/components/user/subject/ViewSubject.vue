<script setup lang="ts">
import type { Subject } from '@/types/api'
import ViewChapter from '@/components/user/chapter/ViewChapter.vue'

defineProps<{
  subject: Subject
}>()
</script>

<template>
  <div>
    <h1>{{ subject.name }}</h1>
    <p>{{ subject.description }}</p>
    <div class="chapters" v-if="subject.chapters.length > 0">
      <ViewChapter
        v-for="chapter in subject.chapters"
        :key="chapter.id"
        :chapter="chapter"
      />
    </div>
    <p v-else>No chapters available for this subject.</p>
  </div>
</template>

<style scoped></style>
