import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/subjects',
      name: 'subject',
      // route level code-splitting
      // this generates a separate chunk (About.[hash].js) for this route
      // which is lazy-loaded when the route is visited.
      component: () => import('../views/SubjectView.vue'),
    },
    {
      path: '/subject/:subjectId',
      name: 'ChapterView',
      component: () => import('@/views/ChapterView.vue'),
      props: true,
    },
    {
      path: '/chapter/:chapterId',
      name: 'QuizView',
      component: () => import('../views/QuizView.vue'),
      props: true,
    },
    {
      path: '/quiz/:quizId',
      name: 'QuestionView',
      component: () => import('@/views/QuestionView.vue'),
      props: true,
    },
    {
      path: '/question/:questionId',
      name: 'OptionView',
      component: () => import('@/views/OptionView.vue'),
      props: true,
    },
  ],
})

export default router
