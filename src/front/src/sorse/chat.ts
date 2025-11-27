import type { ChatResponse, SendMessageData, StartInterviewData } from "./types"

export async function startInterview(data: StartInterviewData): Promise<ChatResponse> {
  // TODO: Раскомментировать когда будет бэкенд
  // const response = await fetch('/api/chat/start', {
  //   method: 'POST',
  //   headers: { 'Content-Type': 'application/json' },
  //   body: JSON.stringify(data)
  // })
  // if (!response.ok) throw new Error('Failed to start interview')
  // return response.json()

  return new Promise((resolve) => {
    setTimeout(() => {
      resolve({
        message: `Отлично, ${data.fullName}! Рад познакомиться. Вы претендуете на позицию "${data.vacancyTitle}". Давайте начнём собеседование. ${data.questions[0] || "Расскажите о себе."}`,
      })
    }, 800)
  })
}

export async function sendMessage(data: SendMessageData): Promise<ChatResponse> {
  // TODO: Раскомментировать когда будет бэкенд
  // const response = await fetch('/api/chat/message', {
  //   method: 'POST',
  //   headers: { 'Content-Type': 'application/json' },
  //   body: JSON.stringify(data)
  // })
  // if (!response.ok) throw new Error('Failed to send message')
  // return response.json()

  return new Promise((resolve) => {
    setTimeout(() => {
      const responses = [
        "Интересный ответ! Можете рассказать подробнее о вашем опыте работы с этим?",
        "Хорошо. А как бы вы решили эту задачу в условиях ограниченного времени?",
        "Понятно. Давайте перейдём к следующему вопросу. Расскажите о сложном проекте, над которым вы работали.",
        "Отлично! Какие технологии вы использовали в этом решении?",
        "Спасибо за код. Можете объяснить логику вашего решения?",
      ]
      resolve({
        message: responses[Math.floor(Math.random() * responses.length)],
      })
    }, 1000)
  })
}
