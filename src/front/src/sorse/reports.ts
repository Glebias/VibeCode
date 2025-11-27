import type { Report } from "./types"

const mockReports: Report[] = [
  {
    id: 1,
    driveLink: "https://drive.google.com/file/d/example1",
  },
  {
    id: 2,
    driveLink: "https://drive.google.com/file/d/example2",
  },
  {
    id: 3,
    driveLink: "https://drive.google.com/file/d/example3",
  },
]

export async function getReports(): Promise<Report[]> {
  // TODO: Раскомментировать когда будет бэкенд
  // const response = await fetch('/api/reports')
  // if (!response.ok) throw new Error('Failed to fetch reports')
  // return response.json()

  return new Promise((resolve) => {
    setTimeout(() => resolve(mockReports), 500)
  })
}

// export async function getReportById(id: number): Promise<Report | null> {
//   // TODO: Раскомментировать когда будет бэкенд
//   // const response = await fetch(`/api/reports/${id}`)
//   // if (!response.ok) return null
//   // return response.json()

//   return new Promise((resolve) => {
//     setTimeout(() => {
//       const report = mockReports.find((r) => r.id === id)
//       resolve(report || null)
//     }, 300)
//   })
// }
