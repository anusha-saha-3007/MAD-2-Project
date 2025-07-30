import {
  createRouter,
  createWebHistory,
  type RouteRecordRaw,
} from 'vue-router'
import HomeView from '@/views/HomeView.vue'
import LoginView from '@/views/LoginView.vue'
import { useAuthStore } from '@/stores/auth'

const _auth = { requiresAuth: true }
const _admin = { requiresRole: 'ADMIN', requiresAuth: true }

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    component: HomeView,
    meta: { ..._auth },
  },
  {
    path: '/login',
    name: 'login',
    component: LoginView,
  },
  {
    path: '/403',
    name: 'unauthorized',
    component: () => import('@/views/403View.vue'),
  },
  {
    path: '/admin',
    name: 'admin',
    component: () => import('@/views/admin/AdminView.vue'),
    meta: { ..._admin },
  },
  {
    path: '/subject/:id',
    name: 'subject',
    component: () => import('@/views/admin/SubjectView.vue'),
    props: true,
  },
  {
    path: '/chapter/:id',
    name: 'chapter',
    component: () => import('@/views/admin/ChapterView.vue'),
    props: true,
  },
  {
    path: '/quiz/:id',
    name: 'quiz',
    component: () => import('@/views/admin/QuizView.vue'),
    props: true,
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

router.beforeEach((to, _from, next) => {
  const auth = useAuthStore()

  if (to.meta.requiresAuth && !auth.token) {
    next({ name: 'login', query: { redirect: to.fullPath } })
    return
  }

  if (to.meta.requiresRole && auth.user?.role !== to.meta.requiresRole) {
    next({ name: 'unauthorized' })
    return
  }

  next()
})

export default router
