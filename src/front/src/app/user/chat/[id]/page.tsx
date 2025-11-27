"use client"

import type React from "react"

import Header from "@/components/Header"
import { sendMessage, startInterview } from "@/sorse/chat"
import { runCode } from "@/sorse/code"
import type { ChatMessage, Vacancy } from "@/sorse/types"
import { getVacancyById } from "@/sorse/vacancies"
import { useParams } from "next/navigation"
import { useCallback, useEffect, useRef, useState } from "react"
import styles from "./page.module.css"

const LANGUAGES = ["JavaScript", "TypeScript", "JSON"]

export default function ChatPage() {
  const params = useParams()
  const vacancyId = Number(params.id)

  const [vacancy, setVacancy] = useState<Vacancy | null>(null)
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [inputText, setInputText] = useState("")
  const [code, setCode] = useState("")
  const [language, setLanguage] = useState("JavaScript")
  const [loading, setLoading] = useState(true)
  const [sending, setSending] = useState(false)
  const [interviewStarted, setInterviewStarted] = useState(false)
  const [consoleOutput, setConsoleOutput] = useState("")
  const [isRunning, setIsRunning] = useState(false)
  const [panelWidth, setPanelWidth] = useState(45) // в процентах
  const [isResizing, setIsResizing] = useState(false)
  const [consoleHeight, setConsoleHeight] = useState(150)
  const [isConsoleResizing, setIsConsoleResizing] = useState(false)

  const messagesEndRef = useRef<HTMLDivElement>(null)
  const textareaRef = useRef<HTMLTextAreaElement>(null)
  const containerRef = useRef<HTMLDivElement>(null)
  const lineNumbersRef = useRef<HTMLDivElement>(null)
  const codeEditorRef = useRef<HTMLTextAreaElement>(null)
  const codePanelRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    async function fetchVacancy() {
      const data = await getVacancyById(vacancyId)
      setVacancy(data)
      setLoading(false)
      if (data) {
        setMessages([
          {
            id: 1,
            text: "Здравствуйте! Добро пожаловать на собеседование. Пожалуйста, введите ваше ФИО.",
            isUser: false,
          },
        ])
      }
    }
    fetchVacancy()
  }, [vacancyId])

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  const handleCodeScroll = () => {
    if (lineNumbersRef.current && codeEditorRef.current) {
      lineNumbersRef.current.scrollTop = codeEditorRef.current.scrollTop
    }
  }

  const handleMouseDown = useCallback((e: React.MouseEvent) => {
    e.preventDefault()
    setIsResizing(true)
  }, [])

  const handleConsoleMouseDown = useCallback((e: React.MouseEvent) => {
    e.preventDefault()
    setIsConsoleResizing(true)
  }, [])

  const handleMouseMove = useCallback(
    (e: MouseEvent) => {
      if (isResizing && containerRef.current) {
        const containerRect = containerRef.current.getBoundingClientRect()
        const newWidth = ((containerRect.right - e.clientX) / containerRect.width) * 100

        if (newWidth >= 25 && newWidth <= 70) {
          setPanelWidth(newWidth)
        }
      }

      if (isConsoleResizing && codePanelRef.current) {
        const panelRect = codePanelRef.current.getBoundingClientRect()
        const newHeight = panelRect.bottom - e.clientY

        if (newHeight >= 80 && newHeight <= 400) {
          setConsoleHeight(newHeight)
        }
      }
    },
    [isResizing, isConsoleResizing],
  )

  const handleMouseUp = useCallback(() => {
    setIsResizing(false)
    setIsConsoleResizing(false)
  }, [])

  useEffect(() => {
    if (isResizing || isConsoleResizing) {
      document.addEventListener("mousemove", handleMouseMove)
      document.addEventListener("mouseup", handleMouseUp)
      document.body.style.cursor = isResizing ? "col-resize" : "row-resize"
      document.body.style.userSelect = "none"
    }

    return () => {
      document.removeEventListener("mousemove", handleMouseMove)
      document.removeEventListener("mouseup", handleMouseUp)
      document.body.style.cursor = ""
      document.body.style.userSelect = ""
    }
  }, [isResizing, isConsoleResizing, handleMouseMove, handleMouseUp])

  const handleRunCode = async () => {
    if (!code.trim() || isRunning) return

    setIsRunning(true)
    setConsoleOutput("Выполнение...")

    try {
      const result = await runCode(code, language)
      if (result.error) {
        setConsoleOutput(`Ошибка: ${result.error}`)
      } else {
        setConsoleOutput(result.output)
      }
    } catch {
      setConsoleOutput("Ошибка выполнения кода")
    } finally {
      setIsRunning(false)
    }
  }

  const handleSendMessage = async () => {
    if ((!inputText.trim() && !code.trim()) || sending) return

    let messageText = inputText.trim()

    if (code.trim()) {
      if (messageText) {
        messageText = `${messageText} ЯЗЫК ПРОГРАММИРОВАНИЯ: ${language} КОД: ${code.trim()}`
      } else {
        messageText = `ЯЗЫК ПРОГРАММИРОВАНИЯ: ${language} КОД: ${code.trim()}`
      }
    }

    const userMessage: ChatMessage = {
      id: messages.length + 1,
      text: messageText,
      isUser: true,
    }

    setMessages((prev) => [...prev, userMessage])
    setInputText("")
    setCode("")
    setConsoleOutput("")
    setSending(true)

    try {
      if (!interviewStarted) {
        const response = await startInterview({
          fullName: inputText.trim(),
          vacancyId: vacancy!.id,
          vacancyTitle: vacancy!.title,
          questions: vacancy!.questions,
        })
        setMessages((prev) => [
          ...prev,
          {
            id: prev.length + 1,
            text: response.message,
            isUser: false,
          },
        ])
        setInterviewStarted(true)
      } else {
        const response = await sendMessage({ message: messageText })
        setMessages((prev) => [
          ...prev,
          {
            id: prev.length + 1,
            text: response.message,
            isUser: false,
          },
        ])
      }
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          id: prev.length + 1,
          text: "Произошла ошибка. Попробуйте ещё раз.",
          isUser: false,
        },
      ])
    } finally {
      setSending(false)
    }
  }

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault()
      handleSendMessage()
    }
  }

  const getLineNumbers = () => {
    const lines = code.split("\n").length
    return Array.from({ length: Math.max(lines, 20) }, (_, i) => i + 1)
  }

  const getPlaceholder = () => {
    switch (language) {
      case "TypeScript":
        return "// Напишите ваш TypeScript код здесь..."
      case "JSON":
        return '{\n  "key": "value"\n}'
      default:
        return "// Напишите ваш JavaScript код здесь..."
    }
  }

  if (loading) {
    return (
      <>
        <Header />
        <main className={styles.main}>
          <p className={styles.loading}>Загрузка...</p>
        </main>
      </>
    )
  }

  if (!vacancy) {
    return (
      <>
        <Header />
        <main className={styles.main}>
          <p className={styles.error}>Вакансия не найдена</p>
        </main>
      </>
    )
  }

  return (
    <>
      <Header />
      <main className={styles.main}>
        <div className={styles.chatContainer} ref={containerRef}>
          <div className={styles.chatPanel}>
            <div className={styles.chatHeader}>
              <h2 className={styles.chatTitle}>{vacancy.title}</h2>
              <span className={styles.chatSubtitle}>Собеседование</span>
            </div>

            <div className={styles.messagesContainer}>
              {messages.map((msg) => (
                <div
                  key={msg.id}
                  className={`${styles.message} ${msg.isUser ? styles.userMessage : styles.botMessage}`}
                >
                  <div className={styles.messageContent}>
                    {msg.text.includes("КОД:") ? (
                      <>
                        <p>{msg.text.split("ЯЗЫК ПРОГРАММИРОВАНИЯ:")[0]}</p>
                        <div className={styles.codePreview}>
                          <span className={styles.codeLang}>{msg.text.match(/ЯЗЫК ПРОГРАММИРОВАНИЯ: (\w+)/)?.[1]}</span>
                          <pre>{msg.text.match(/КОД: ([\s\S]+)/)?.[1]}</pre>
                        </div>
                      </>
                    ) : (
                      <p>{msg.text}</p>
                    )}
                  </div>
                </div>
              ))}
              {sending && (
                <div className={`${styles.message} ${styles.botMessage}`}>
                  <div className={styles.messageContent}>
                    <div className={styles.typing}>
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>

            <div className={styles.inputContainer}>
              <textarea
                ref={textareaRef}
                className={styles.textInput}
                placeholder="Введите сообщение..."
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                onKeyDown={handleKeyDown}
                rows={2}
              />
              <button
                className={styles.sendButton}
                onClick={handleSendMessage}
                disabled={sending || (!inputText.trim() && !code.trim())}
              >
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
                  <path d="M231.87,114l-168-95.89A16,16,0,0,0,40.92,37.34L71.55,128,40.92,218.67A16,16,0,0,0,56,240a16.15,16.15,0,0,0,7.93-2.1l167.92-96.05a16,16,0,0,0,.05-27.89ZM56,224a.56.56,0,0,1,0-.12L85.74,136H144a8,8,0,0,0,0-16H85.74L56.06,32.16A.46.46,0,0,1,56,32l168,95.83Z" />
                </svg>
              </button>
            </div>
          </div>

          <div className={styles.resizer} onMouseDown={handleMouseDown}>
            <div className={styles.resizerLine} />
          </div>

          <div className={styles.codePanel} style={{ width: `${panelWidth}%` }} ref={codePanelRef}>
            <div className={styles.codeHeader}>
              <span className={styles.codeTitle}>Редактор кода</span>
              <div className={styles.codeActions}>
                <select
                  className={styles.languageSelect}
                  value={language}
                  onChange={(e) => setLanguage(e.target.value)}
                >
                  {LANGUAGES.map((lang) => (
                    <option key={lang} value={lang}>
                      {lang}
                    </option>
                  ))}
                </select>
                <button className={styles.runButton} onClick={handleRunCode} disabled={!code.trim() || isRunning}>
                  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                    <path d="M8 5v14l11-7z" />
                  </svg>
                  {isRunning ? "Запуск..." : "Запустить"}
                </button>
              </div>
            </div>

            <div className={styles.editorContainer}>
              <div className={styles.editorWrapper}>
                <div className={styles.lineNumbers} ref={lineNumbersRef}>
                  {getLineNumbers().map((num) => (
                    <span key={num}>{num}</span>
                  ))}
                </div>
                <textarea
                  ref={codeEditorRef}
                  className={styles.codeEditor}
                  placeholder={getPlaceholder()}
                  value={code}
                  onChange={(e) => setCode(e.target.value)}
                  onScroll={handleCodeScroll}
                  spellCheck={false}
                />
              </div>
            </div>

            <div className={styles.consoleResizer} onMouseDown={handleConsoleMouseDown}>
              <div className={styles.consoleResizerLine} />
            </div>

            <div className={styles.consolePanel} style={{ height: consoleHeight }}>
              <div className={styles.consoleHeader}>
                <span>Консоль</span>
                {consoleOutput && (
                  <button className={styles.clearConsole} onClick={() => setConsoleOutput("")}>
                    Очистить
                  </button>
                )}
              </div>
              <div className={styles.consoleOutput}>{consoleOutput || "Вывод появится здесь после запуска кода"}</div>
            </div>

            <div className={styles.codeFooter}>
              <span className={styles.codeHint}>Код будет отправлен вместе с сообщением</span>
            </div>
          </div>
        </div>
      </main>
    </>
  )
}
