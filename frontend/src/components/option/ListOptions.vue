<script setup lang="ts">
import checkmark from '@/assets/svg/checkmark.svg'
import { defineProps } from 'vue'
import type { Question } from '@/types/api'

const props = defineProps<{
  question: Question
}>()
</script>

<template>
  <ul>
    <li v-for="option in question.options" :key="option.id">
      <span>
        {{ option.text }}
        <img
          :src="checkmark"
          alt="Correct Option"
          class="checkmark"
          v-if="option.is_correct"
        />
      </span>
    </li>
  </ul>
</template>

<style scoped>
li {
  span {
    display: flex;
    align-items: center;
    .checkmark {
      margin-left: 4px;
      width: 16px;
      height: 16px;
    }
  }
}
</style>
