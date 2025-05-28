export type Subject = {
  id: number
  name: string
  description: string
  chapters: Chapter[]
}
export type Chapter = {
  id: number
  subject_id: number
  name: string
  description: string
  quizzes: Quiz[]
}
export type Quiz = {
  id: number
  title: string
  description: string
  chapter_id: number
  date_of_quiz: string
  duration: number
  questions: Question[]
}

export type Question = {
  id: number
  quiz_id: number
  question_text: string
  options: Option[]
}

export type Option = {
  id: number
  question_id: number
  option_text: string
  is_correct: boolean
}
