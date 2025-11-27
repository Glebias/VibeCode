export interface CodeRunResult {
  output: string
  error?: string
}

function stripTypeScriptTypes(code: string): string {
  // Упрощённое удаление TypeScript типов
  return (
    code
      // Убираем : type annotations
      .replace(/:\s*(string|number|boolean|any|void|never|unknown|object|null|undefined)(\[\])?/g, "")
      // Убираем параметры с типами в функциях
      .replace(/:\s*\w+(\[\])?\s*([,)])/g, "$2")
      // Убираем interface и type declarations
      .replace(/^(interface|type)\s+\w+\s*\{[^}]*\}\s*/gm, "")
      .replace(/^(interface|type)\s+\w+\s*=\s*[^;]+;?\s*/gm, "")
      // Убираем as type assertions
      .replace(/\s+as\s+\w+(\[\])?/g, "")
      // Убираем generic типы <T>
      .replace(/<\w+(\s*,\s*\w+)*>/g, "")
  )
}

export async function runCode(code: string, language: string): Promise<CodeRunResult> {
  // TODO: Раскомментировать когда будет бэкенд
  // const response = await fetch('/api/code/run', {
  //   method: 'POST',
  //   headers: { 'Content-Type': 'application/json' },
  //   body: JSON.stringify({ code, language })
  // })
  // if (!response.ok) throw new Error('Failed to run code')
  // return response.json()

  if (language === "JavaScript") {
    try {
      const logs: string[] = []
      const originalLog = console.log
      console.log = (...args) => {
        logs.push(args.map((arg) => (typeof arg === "object" ? JSON.stringify(arg, null, 2) : String(arg))).join(" "))
      }

      // eslint-disable-next-line no-eval
      const result = eval(code)
      console.log = originalLog

      let output = logs.join("\n")
      if (result !== undefined && logs.length === 0) {
        output = String(result)
      } else if (result !== undefined && logs.length > 0) {
        output += "\n=> " + String(result)
      }

      return { output: output || "undefined" }
    } catch (err) {
      return {
        output: "",
        error: err instanceof Error ? err.message : "Ошибка выполнения",
      }
    }
  } else if (language === "TypeScript") {
    try {
      // Конвертируем TypeScript в JavaScript (упрощённо)
      const jsCode = stripTypeScriptTypes(code)

      const logs: string[] = []
      const originalLog = console.log
      console.log = (...args) => {
        logs.push(args.map((arg) => (typeof arg === "object" ? JSON.stringify(arg, null, 2) : String(arg))).join(" "))
      }

      // eslint-disable-next-line no-eval
      const result = eval(jsCode)
      console.log = originalLog

      let output = logs.join("\n")
      if (result !== undefined && logs.length === 0) {
        output = String(result)
      } else if (result !== undefined && logs.length > 0) {
        output += "\n=> " + String(result)
      }

      return { output: output || "undefined" }
    } catch (err) {
      return {
        output: "",
        error: err instanceof Error ? err.message : "Ошибка выполнения",
      }
    }
  } else if (language === "JSON") {
    try {
      const parsed = JSON.parse(code)
      const formatted = JSON.stringify(parsed, null, 2)
      return { output: `✓ JSON валиден\n\n${formatted}` }
    } catch (err) {
      return {
        output: "",
        error: err instanceof Error ? err.message : "Невалидный JSON",
      }
    }
  } else {
    return {
      output: `Запуск ${language} кода будет доступен после подключения бэкенда`,
    }
  }
}
