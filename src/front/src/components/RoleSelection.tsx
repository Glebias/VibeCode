"use client"

import Link from "next/link"
import styles from "./RoleSelection.module.css"

export default function RoleSelection() {
  return (
    <div className={styles.container}>
      <h1 className={styles.title}>Добро пожаловать</h1>
      <p className={styles.subtitle}>Выберите вашу роль для продолжения</p>

      <div className={styles.cards}>
        <Link href="/user/vacancies" className={styles.card}>
          <div className={styles.cardIcon}>
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
              <path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24ZM74.08,197.5a64,64,0,0,1,107.84,0,87.83,87.83,0,0,1-107.84,0ZM96,120a32,32,0,1,1,32,32A32,32,0,0,1,96,120Zm97.76,66.41a79.66,79.66,0,0,0-36.06-28.75,48,48,0,1,0-59.4,0,79.66,79.66,0,0,0-36.06,28.75,88,88,0,1,1,131.52,0Z" />
            </svg>
          </div>
          <span className={styles.cardTitle}>Пользователь</span>
          <span className={styles.cardDescription}>Просмотр вакансий и прохождение собеседований</span>
        </Link>

        <Link href="/admin/reports" className={styles.card}>
          <div className={styles.cardIcon}>
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
              <path d="M205.66,61.64l-17.3-17.3A8,8,0,0,0,176,48V72H152a8,8,0,0,0,0,16h24v24a8,8,0,0,0,16,0V88h24a8,8,0,0,0,0-16H192V48A8,8,0,0,0,205.66,61.64ZM128,128a40,40,0,1,0-40-40A40,40,0,0,0,128,128Zm0-64a24,24,0,1,1-24,24A24,24,0,0,1,128,64Zm56,144a8,8,0,0,1-8,8H80a8,8,0,0,1,0-16,24,24,0,0,1,24-24h48a24,24,0,0,1,24,24A8,8,0,0,1,184,208Zm-64-24a40.07,40.07,0,0,0-38.4,28.8A8,8,0,0,1,72,200V184a56.06,56.06,0,0,1,56-56h0a56.06,56.06,0,0,1,56,56v16a8,8,0,0,1-9.6,12.8A40.07,40.07,0,0,0,136,184Z" />
            </svg>
          </div>
          <span className={styles.cardTitle}>Администратор</span>
          <span className={styles.cardDescription}>Управление вакансиями и просмотр отчетов</span>
        </Link>
      </div>
    </div>
  )
}
