"use client"

import Header from "@/components/Header"
import type { Vacancy } from "@/sorse/types"
import { getVacancies } from "@/sorse/vacancies"
import Link from "next/link"
import { useEffect, useState } from "react"
import styles from "./page.module.css"

export default function UserVacanciesPage() {
  const [vacancies, setVacancies] = useState<Vacancy[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchVacancies() {
      const data = await getVacancies()
      // console.log(data)
      setVacancies(data.vacancies)
      setLoading(false)
    }
    fetchVacancies()
  }, [])

  return (
    <>
      <Header />
      <main className={styles.main}>
        <div className={styles.container}>
          <h1 className={styles.title}>Вакансии</h1>

          {loading ? (
            <p className={styles.loading}>Загрузка...</p>
          ) : (
            <div className={styles.grid}>
              {vacancies.map((vacancy) => (
                <Link key={vacancy.id} href={`/user/chat/${vacancy.id}`} className={styles.card}>
                  <h2 className={styles.cardTitle}>{vacancy.title}</h2>
                  <p className={styles.cardReq}>{vacancy.description}</p>
                </Link>
              ))}
            </div>
          )}
        </div>
      </main>
    </>
  )
}
