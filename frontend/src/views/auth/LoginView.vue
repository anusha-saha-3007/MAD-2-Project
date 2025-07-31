<script setup lang="ts">
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import api from '@/services/interceptor'
import type { LoginResponse } from '@/types/api'
import router from '@/router'
import { useRoute } from 'vue-router'

const route = useRoute()
const email = ref('')
const password = ref('')
const auth = useAuthStore()

const login = async (event: Event) => {
  event.preventDefault()
  api
    .post('/auth/login', {
      email: email.value,
      password: password.value,
    })
    .then((response) => {
      const resp: LoginResponse = response.data
      auth.login(resp.access_token, resp.user)
      router.push(route?.query.redirect?.toString() || '/')
    })
    .catch((error) => {
      console.error('Login failed:', error)
    })
}
</script>

<template>
  <form @submit="login">
    <div>
      <label for="email">Email:</label>
      <input type="email" id="email" v-model="email" required />
    </div>
    <div>
      <label for="password">Password:</label>
      <input type="password" id="password" v-model="password" required />
    </div>
    <button type="submit">Login</button>
  </form>
</template>

<style scoped></style>
