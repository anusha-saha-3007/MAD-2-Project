export type Role = 'USER' | 'ADMIN'

export type User = {
  id: string
  name?: string
  email: string
  role: Role
  active: boolean
}

export type LoginResponse = {
  access_token: string
  user: User
}

export type Subject = {
  id: number
  name: string
  description: string
  chapters: Chapter[]
}

export type Chapter = {
  id: number
  name: string
  description: string
  subject_id: number
  quizzes: Quiz[]
}

type Minutes = number & { __brand: 'Minutes' }

type ISODate = `${number}-${number}-${number}` & { __brand: 'ISODate' }

export type Quiz = {
  id: number
  name: string
  description: string
  date: ISODate
  duration: Minutes
  chapter_id: number
  questions: Question[]
}

export type Question = {
  id: number
  text: string
  is_msq: boolean
  quiz_id: number
  options: Option[]
}

export type Option = {
  id: number
  text: string
  is_correct: boolean
  question_id: number
}

type ISODateTime =
  `${number}-${number}-${number}T${number}:${number}:${number}Z` & {
    __brand: 'ISODateTime'
  }

export type Attempt = {
  id: number
  user_id: string
  quiz_id: number
  timestamp: ISODateTime
  score: number
  submissions: Submission[]
}

export type Submission = {
  id: number
  attempt_id: number
  option_id: number
}
