"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Shield, User } from "lucide-react"
import { useRouter } from "next/navigation"
import Header from "./Header"

export default function RoleSelection() {
  const router = useRouter()

  return (
    <>
      <Header />
      <div className="text-center pt-14">
        <h1 className="text-4xl font-bold text-foreground mb-2">Выберите роль</h1>
        <p className="text-lg text-muted-foreground mb-12">Для продолжения выберите вашу роль в системе</p>

        <div className="flex gap-8 justify-center flex-wrap">
          <Card
            className="w-72 cursor-pointer transition-all duration-300 hover:border-primary hover:-translate-y-2 hover:shadow-xl hover:shadow-primary/20"
            onClick={() => router.push("/user/vacancies")}
          >
            <CardHeader className="text-center pb-2">
              <div className="w-20 h-20 rounded-full bg-gradient-to-br from-primary to-primary/70 flex items-center justify-center mx-auto mb-4">
                <User className="h-10 w-10 text-primary-foreground" />
              </div>
              <CardTitle className="text-xl">Пользователь</CardTitle>
            </CardHeader>
            <CardContent>
              <CardDescription className="text-center">Просмотр вакансий и прохождение собеседований</CardDescription>
            </CardContent>
          </Card>

          <Card
            className="w-72 cursor-pointer transition-all duration-300 hover:border-primary hover:-translate-y-2 hover:shadow-xl hover:shadow-primary/20"
            onClick={() => router.push("/admin/reports")}
          >
            <CardHeader className="text-center pb-2">
              <div className="w-20 h-20 rounded-full bg-gradient-to-br from-primary to-primary/70 flex items-center justify-center mx-auto mb-4">
                <Shield className="h-10 w-10 text-primary-foreground" />
              </div>
              <CardTitle className="text-xl">Администратор</CardTitle>
            </CardHeader>
            <CardContent>
              <CardDescription className="text-center">Управление вакансиями и просмотр отчетов</CardDescription>
            </CardContent>
          </Card>
        </div>
      </div>
    </>
  )
}
