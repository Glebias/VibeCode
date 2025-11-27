export interface Vacancy {
  id: number
  title: string
  req: string
  questions: string[]
}

export interface CreateVacancyData {
  title: string
  description: string
  questions: string[]
}

export interface Report {
  id: number
  driveLink: string
}

export interface ChatMessage {
  id: number
  text: string
  isUser: boolean
}

export interface StartInterviewData {
  fullName: string
  vacancyId: number
  vacancyTitle: string
  questions: string[]
}

export interface SendMessageData {
  message: string
}

export interface ChatResponse {
  message: string
}
