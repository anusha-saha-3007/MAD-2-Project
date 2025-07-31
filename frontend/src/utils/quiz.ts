import type { Quiz } from '@/types/api'

export const isQuizToday = (quiz: Quiz): boolean => {
  // Check if quiz date (YYYY-MM-DD) is exact same as today's date
  const today = new Date()
  const quizDate = new Date(quiz.date)
  return (
    today.getFullYear() === quizDate.getFullYear() &&
    today.getMonth() === quizDate.getMonth() &&
    today.getDate() === quizDate.getDate()
  )
}

export const isQuizValid = (quiz: Quiz): boolean => {
  return isQuizToday(quiz) && quiz.questions.length > 0
}
