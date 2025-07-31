<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'
const auth = useAuthStore()
const router = useRouter()
const logout = () => {
  auth.logout()
  router.push('/login')
}
</script>

<template>
  <header>
    <nav>
      <RouterLink to="/">Home</RouterLink>
      <RouterLink to="/login">Login</RouterLink>
      <RouterLink to="/admin">Admin</RouterLink>
      <RouterLink to="/attempts">Attempts</RouterLink>
      <RouterLink to="/search">Search</RouterLink>
      <a @click="logout">Logout</a>
    </nav>
  </header>
  <RouterView />
</template>

<style scoped></style>
