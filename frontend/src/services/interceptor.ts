import axios from 'axios'
import router from '@/router'
import { useAuthStore } from '@/stores/auth'

const API_BASE = 'http://127.0.0.1:5000'
const LOGIN_URL = '/auth/login'
const REGISTER_URL = '/auth/register'

const api = axios.create({ baseURL: API_BASE })

const PUBLIC_ENDPOINTS = [LOGIN_URL, REGISTER_URL]

api.interceptors.request.use((config) => {
  const auth = useAuthStore()
  const isPublic = PUBLIC_ENDPOINTS.some((url) => config.url?.includes(url))

  if (!isPublic && auth.token) {
    config.headers.Authorization = `Bearer ${auth.token}`
  }

  return config
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if ([401, 403].includes(error.response?.status)) {
      const auth = useAuthStore()
      auth.logout()
      router.push({
        name: 'login',
        query: { redirect: router.currentRoute.value.fullPath },
      })
    }
    return Promise.reject(error)
  },
)

export default api
