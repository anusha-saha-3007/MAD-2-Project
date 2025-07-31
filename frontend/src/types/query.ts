import type { ISODate } from './generic'

export type SubjectQuery = {
  name?: string
  description?: string
}

export type ChapterQuery = SubjectQuery & {
  subject_id?: number
}

export type QuizQuery = SubjectQuery & {
  date?: ISODate
  chapter_id?: number
}

export type QuestionQuery = {
  text?: string
  is_msq?: boolean
  quiz_id?: number
}

export type OptionQuery = {
  text?: string
  is_correct?: boolean
  question_id?: number
}
