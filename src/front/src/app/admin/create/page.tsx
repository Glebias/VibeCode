"use client"

import Header from "@/components/Header"
import { createVacancy } from "@/sorse/vacancies"
import type React from "react"
import { useState } from "react"
import styles from "./page.module.css"

export default function AdminCreatePage() {
  const [title, setTitle] = useState("")
  const [description, setReq] = useState("")
  const [questions, setQuestions] = useState<string[]>([""])
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState(false)

  const handleAddQuestion = () => {
    setQuestions([...questions, ""])
  }

  const handleRemoveQuestion = (index: number) => {
    if (questions.length > 1) {
      setQuestions(questions.filter((_, i) => i !== index))
    }
  }

  const handleQuestionChange = (index: number, value: string) => {
    const updated = [...questions]
    updated[index] = value
    setQuestions(updated)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!title.trim() || !description.trim()) return

    const filteredQuestions = questions.filter((q) => q.trim() !== "")
    if (filteredQuestions.length === 0) return

    setLoading(true)
    await createVacancy({ title, description, questions: filteredQuestions })
    setLoading(false)
    setSuccess(true)
    setTitle("")
    setReq("")
    setQuestions([""])

    setTimeout(() => {
      setSuccess(false)
    }, 3000)
  }

  return (
    <>
      <Header />
      <main className={styles.main}>
        <div className={styles.container}>
          <h1 className={styles.title}>Создание вакансии</h1>

          <form className={styles.form} onSubmit={handleSubmit}>
            <div className={styles.field}>
              <label className={styles.label}>Название вакансии</label>
              <input
                type="text"
                className={styles.input}
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                placeholder="Frontend Developer"
                required
              />
            </div>

            <div className={styles.field}>
              <label className={styles.label}>Требования</label>
              <textarea
                className={styles.textarea}
                value={description}
                onChange={(e) => setReq(e.target.value)}
                placeholder="React, TypeScript, 2+ года опыта..."
                required
              />
            </div>

            <div className={styles.field}>
              <label className={styles.label}>Вопросы для собеседования</label>
              <div className={styles.questionsList}>
                {questions.map((question, index) => (
                  <div key={index} className={styles.questionRow}>
                    <span className={styles.questionNumber}>{index + 1}</span>
                    <input
                      type="text"
                      className={styles.questionInput}
                      value={question}
                      onChange={(e) => handleQuestionChange(index, e.target.value)}
                      placeholder="Введите вопрос..."
                    />
                    {questions.length > 1 && (
                      <button type="button" className={styles.removeButton} onClick={() => handleRemoveQuestion(index)}>
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
                          <path d="M205.66,194.34a8,8,0,0,1-11.32,11.32L128,139.31,61.66,205.66a8,8,0,0,1-11.32-11.32L116.69,128,50.34,61.66A8,8,0,0,1,61.66,50.34L128,116.69l66.34-66.35a8,8,0,0,1,11.32,11.32L139.31,128Z" />
                        </svg>
                      </button>
                    )}
                  </div>
                ))}
              </div>
              <button type="button" className={styles.addButton} onClick={handleAddQuestion}>
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
                  <path d="M224,128a8,8,0,0,1-8,8H136v80a8,8,0,0,1-16,0V136H40a8,8,0,0,1,0-16h80V40a8,8,0,0,1,16,0v80h80A8,8,0,0,1,224,128Z" />
                </svg>
                Добавить вопрос
              </button>
            </div>

            <button type="submit" className={styles.button} disabled={loading}>
              {loading ? "Создание..." : "Создать вакансию"}
            </button>

            {success && <p className={styles.success}>Вакансия успешно создана!</p>}
          </form>
        </div>
      </main>
    </>
  )
}
