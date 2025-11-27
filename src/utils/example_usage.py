from code_executor import DockerPythonExecutor, execute_python_code


def main() -> None:
    # Простой способ
    code1 = "print('Hello, World!')\nfor i in range(3):\n    print(f'Number: {i}')"

    result1 = execute_python_code(code1)
    print("Результат 1:")
    print(f"Успех: {result1['success']}")
    print(f"Вывод: {result1['output']}")
    print(f"Ошибка: {result1['error']}")
    print("-" * 50)

    # Код с ошибкой
    code2 = "print('Start')\nundefined_variable\nprint('End')"

    result2 = execute_python_code(code2)
    print("Результат 2 (с ошибкой):")
    print(f"Успех: {result2['success']}")
    print(f"Вывод: {result2['output']}")
    print(f"Ошибка: {result2['error']}")
    print("-" * 50)

    # Использование класса
    executor = DockerPythonExecutor(timeout=10)

    # Сложный код
    code3 = """
import math
def calculate_circle_area(radius):
    return math.pi * radius ** 2

result = calculate_circle_area(5)
print(f"Площадь круга: {result:.2f}")
"""

    result3 = executor.execute_code(code3)
    print("Результат 3 (класс):")
    print(f"Успех: {result3.success}")
    print(f"Вывод: {result3.output}")
    print(f"Ошибка: {result3.error}")


if __name__ == "__main__":
    main()
