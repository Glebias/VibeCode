"use client"

import { useEffect, useState } from "react"
import Header from "@/components/Header"
import { getReports } from "@/sorse/reports"
import type { Report } from "@/sorse/types"
import styles from "./page.module.css"

export default function AdminReportsPage() {
  const [reports, setReports] = useState<Report[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchReports() {
      const data = await getReports()
      setReports(data)
      setLoading(false)
    }
    fetchReports()
  }, [])

  return (
    <>
      <Header />
      <main className={styles.main}>
        <div className={styles.container}>
          <h1 className={styles.title}>Отчеты</h1>

          {loading ? (
            <p className={styles.loading}>Загрузка...</p>
          ) : (
            <div className={styles.grid}>
              {reports.map((report) => (
                <a
                  key={report.id}
                  href={report.driveLink}
                  target="_blank"
                  rel="noopener noreferrer"
                  className={styles.card}
                >
                  <div className={styles.cardIcon}>
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
                      <path d="M213.66,82.34l-56-56A8,8,0,0,0,152,24H56A16,16,0,0,0,40,40V216a16,16,0,0,0,16,16H200a16,16,0,0,0,16-16V88A8,8,0,0,0,213.66,82.34ZM160,51.31,188.69,80H160ZM200,216H56V40h88V88a8,8,0,0,0,8,8h48V216Z" />
                    </svg>
                  </div>
                  <span className={styles.cardLink}>Открыть отчет #{report.id}</span>
                  <div className={styles.cardArrow}>
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
                      <path d="M224,104a8,8,0,0,1-16,0V59.31l-66.34,66.35a8,8,0,0,1-11.32-11.32L196.69,48H152a8,8,0,0,1,0-16h64a8,8,0,0,1,8,8Zm-40,24a8,8,0,0,0-8,8v72H48V80h72a8,8,0,0,0,0-16H48A16,16,0,0,0,32,80V208a16,16,0,0,0,16,16H176a16,16,0,0,0,16-16V136A8,8,0,0,0,184,128Z" />
                    </svg>
                  </div>
                </a>
              ))}
            </div>
          )}
        </div>
      </main>
    </>
  )
}
