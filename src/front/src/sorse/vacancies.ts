import type { CreateVacancyData, Vacancy } from "./types"

const mockVacancies: Vacancy[] = [
  {
    id: 1,
    title: "Frontend Developer",
    req: "React, TypeScript, CSS, 2+ года опыта",
    questions: [
      "Что такое Virtual DOM и как он работает?",
      "Объясните разницу между useEffect и useLayoutEffect",
      "Как бы вы оптимизировали производительность React приложения?",
    ],
  },
  {
    id: 2,
    title: "Backend Developer",
    req: "Node.js, PostgreSQL, REST API, 3+ года опыта",
    questions: [
      "Как работает Event Loop в Node.js?",
      "Расскажите о различных типах JOIN в SQL",
      "Как вы обеспечиваете безопасность REST API?",
    ],
  },
  {
    id: 3,
    title: "Fullstack Developer",
    req: "React, Node.js, MongoDB, Docker, 4+ года опыта",
    questions: [
      "Опишите архитектуру вашего последнего проекта",
      "Как вы организуете взаимодействие frontend и backend?",
      "Расскажите об опыте работы с Docker",
    ],
  },
  {
    id: 4,
    title: "DevOps Engineer",
    req: "Linux, Docker, Kubernetes, CI/CD, AWS",
    questions: [
      "Как настроить CI/CD пайплайн?",
      "Расскажите о различиях между Docker и Kubernetes",
      "Как вы мониторите production системы?",
    ],
  },
]

export async function getVacancies(): Promise<Vacancy[]> {
  // TODO: Раскомментировать когда будет бэкенд
  const response = await fetch('http://127.0.0.1:8000/vacancies/')
  if (!response.ok) throw new Error('Failed to fetch vacancies')
  return response.json()

  return new Promise((resolve) => {
    setTimeout(() => resolve(mockVacancies), 500)
  })
}

export async function getVacancyById(id: number): Promise<Vacancy | null> {
  // TODO: Раскомментировать когда будет бэкенд
  const response = await fetch('http://127.0.0.1:8000/vacancies/')
  if (!response.ok) throw new Error('Failed to fetch vacancies')
  const data = response.json()
return data.vacancies.find((element) => element.id === id)

  // return new Promise((resolve) => {
  //   setTimeout(() => {
  //     const vacancy = mockVacancies.find((v) => v.id === id)
  //     resolve(vacancy || null)
  //   }, 300)
  // })
}

export async function createVacancy(data: CreateVacancyData): Promise<Vacancy> {
  // TODO: Раскомментировать когда будет бэкенд
  const response = await fetch('http://127.0.0.1:8000/vacancies/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  })
  if (!response.ok) throw new Error('Failed to create vacancy')
  return response.json()

  return new Promise((resolve) => {
    setTimeout(() => {
      const newVacancy: Vacancy = {
        id: mockVacancies.length + 1,
        ...data,
      }
      mockVacancies.push(newVacancy)
      resolve(newVacancy)
    }, 500)
  })
}

// export async function deleteVacancy(id: number): Promise<boolean> {
//   // TODO: Раскомментировать когда будет бэкенд
//   // const response = await fetch(`/api/vacancies/${id}`, {
//   //   method: 'DELETE'
//   // })
//   // return response.ok

//   return new Promise((resolve) => {
//     setTimeout(() => resolve(true), 300)
//   })
// }
