export type Quiz = {
  id: number
  title: string
  description: string
  questions: Question[]
}

export type Question = {
  id: number
  quiz_id: number
  question: string
  answer: string
}
