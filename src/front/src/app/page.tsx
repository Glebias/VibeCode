import RoleSelection from "@/components/RoleSelection"
import styles from "./page.module.css"

export default function HomePage() {
  return (
    <main className={styles.main}>
      <RoleSelection />
    </main>
  )
}
