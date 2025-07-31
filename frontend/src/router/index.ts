import {
  createRouter,
  createWebHistory,
  type RouteRecordRaw,
} from 'vue-router'
import HomeView from '@/views/user/HomeView.vue'
import LoginView from '@/views/auth/LoginView.vue'
import { useAuthStore } from '@/stores/auth'

const _auth = { requiresAuth: true }
const _admin = { requiresRole: 'ADMIN', requiresAuth: true }

const authRoutes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'login',
    component: LoginView,
  },
  {
    path: '/403',
    name: 'unauthorized',
    component: () => import('@/views/auth/403View.vue'),
  },
]

const userRoutes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    component: HomeView,
    meta: { ..._auth },
  },
  {
    path: '/search',
    name: 'search',
    component: () => import('@/views/user/SearchView.vue'),
    meta: { ..._auth },
  },
  {
    path: '/quiz/:id/attempt',
    name: 'quiz-attempt',
    component: () => import('@/views/user/QuizAttemptView.vue'),
    props: true,
    meta: { ..._auth },
  },
  {
    path: '/attempts',
    name: 'attempt-list',
    component: () => import('@/views/user/AttemptList.vue'),
    meta: { ..._auth },
  },
]

const adminRoutes: RouteRecordRaw[] = [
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
    meta: { ..._admin },
  },
  {
    path: '/chapter/:id',
    name: 'chapter',
    component: () => import('@/views/admin/ChapterView.vue'),
    props: true,
    meta: { ..._admin },
  },
  {
    path: '/quiz/:id',
    name: 'quiz',
    component: () => import('@/views/admin/QuizView.vue'),
    props: true,
    meta: { ..._admin },
  },
]

const routes: RouteRecordRaw[] = [...authRoutes, ...userRoutes, ...adminRoutes]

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
