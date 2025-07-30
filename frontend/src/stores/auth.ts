import type { User } from '@/types/api'
import { defineStore } from 'pinia'

type AuthState = {
  token: string | null
  user: User | null
}

export const useAuthStore = defineStore('auth', {
  state: (): AuthState => ({
    token: null,
    user: null,
  }),

  actions: {
    loadFromLocalStorage() {
      this.token = localStorage.getItem('access_token')
      const user = localStorage.getItem('user')
      this.user = user ? (JSON.parse(user) as User) : null
    },

    login(token: string, user: User) {
      this.token = token
      this.user = user
      localStorage.setItem('access_token', token)
      localStorage.setItem('user', JSON.stringify(user))
    },

    logout() {
      this.token = null
      this.user = null
      localStorage.removeItem('access_token')
      localStorage.removeItem('user')
    },
  },
})
