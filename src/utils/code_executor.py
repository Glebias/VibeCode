import logging
import uuid
from dataclasses import dataclass
from typing import Any, Dict

import docker

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ExecutionResult:
    """Результат выполнения кода"""

    success: bool
    output: str
    error: str
    execution_time: float
    container_id: str


class DockerPythonExecutor:
    """Выполняет Python код в изолированном Docker контейнере"""

    def __init__(self, image: str = "python:3.11-slim", timeout: int = 30):
        """
        Args:
            image: Docker образ Python
            timeout: Таймаут выполнения в секундах
        """
        self.client = docker.from_env()
        self.image = image
        self.timeout = timeout

    def execute_code(
        self, code: str, python_version: str = "python3"
    ) -> ExecutionResult:
        """
        Выполняет Python код в Docker контейнере

        Args:
            code: Python код для выполнения
            python_version: Версия Python (python3, python3.11 и т.д.)

        Returns:
            ExecutionResult: Результат выполнения
        """
        container_id = str(uuid.uuid4())[:8]

        try:
            # Создаем контейнер
            container = self.client.containers.run(
                image=self.image,
                command=f'timeout {self.timeout} {python_version} -c "{self._escape_code(code)}"',
                detach=True,
                name=f"python_exec_{container_id}",
                mem_limit="100m",  # Ограничение памяти
                cpu_period=100000,
                cpu_quota=50000,  # Ограничение CPU
                network_mode="none",  # Отключаем сеть для безопасности
            )

            # Ждем завершения
            result = container.wait(timeout=self.timeout + 5)
            exit_code = result["StatusCode"]

            # Получаем вывод
            logs = container.logs().decode("utf-8", errors="ignore")

            # Удаляем контейнер
            container.remove(force=True)

            return ExecutionResult(
                success=exit_code == 0,
                output=logs if exit_code == 0 else "",
                error=logs if exit_code != 0 else "",
                execution_time=0.0,  # Можно добавить вычисление времени
                container_id=container_id,
            )

        except docker.errors.ContainerError as e:
            return ExecutionResult(
                success=False,
                output="",
                error=f"Container error: {str(e)}",
                execution_time=0.0,
                container_id=container_id,
            )
        except docker.errors.ImageNotFound:
            return ExecutionResult(
                success=False,
                output="",
                error=f"Docker image {self.image} not found",
                execution_time=0.0,
                container_id=container_id,
            )
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return ExecutionResult(
                success=False,
                output="",
                error=f"Execution failed: {str(e)}",
                execution_time=0.0,
                container_id=container_id,
            )

    def _escape_code(self, code: str) -> str:
        """Экранирует код для выполнения в shell"""
        return code.replace('"', '\\"').replace("$", "\\$").replace("`", "\\`")


# Упрощенная версия для быстрого использования
def execute_python_code(code: str, timeout: int = 30) -> Dict[str, Any]:
    """
    Простая функция для выполнения Python кода

    Args:
        code: Python код для выполнения
        timeout: Таймаут в секундах

    Returns:
        Dict с результатами выполнения
    """
    executor = DockerPythonExecutor(timeout=timeout)
    result = executor.execute_code(code)

    return {
        "success": result.success,
        "output": result.output,
        "error": result.error,
        "execution_time": result.execution_time,
        "container_id": result.container_id,
    }
