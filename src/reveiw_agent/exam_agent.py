import random
from dataclasses import field
from typing import List

from src.utils.make_model_request import make_request
from src.utils.model_names import CODE_MODEL, UNIV_MODEL
from src.utils.prompts.analyze_code_answer_prompt import PROMPT as CODE_ANALYSIS_PROMPT
from src.utils.prompts.analyze_question_answer_prompt import (
    PROMPT as QUESTION_ANALYSIS_PROMPT,
)
from src.utils.prompts.code_generation_prompt import PROMPT as CODE_SYS_PROMPT
from src.utils.prompts.main_system_prompt import PROMPT as MAIN_SYS_PROMPT
from src.utils.prompts.make_report_report import PROMPT as REPORT_PROMPT


class Main_revier:
    """Класс для управления процессом технического собеседования."""

    number_of_tasks: int = 0
    vacancy_tasks: str
    position: str
    candidate_name: str

    def __init__(
        self,
        candidate_name: str,
        vacancy_tasks: str,
        position: str,
        number_of_tasks: int,
    ):
        """Конструктор инициализации."""
        self.vacancy_tasks = vacancy_tasks
        self.position = position
        self.number_of_tasks = number_of_tasks
        self.candidate_name = candidate_name
        self.chat_history = []

    def start_review(self):
        """Начало собеса, выбор первой задачи из загруженных"""
        first_task = random.choice(self.vacancy_tasks)
        self.chat_history.append(f"/first code task: str\n{first_task}")
        print(self.chat_history)
        return first_task

    def decide_next_step(self, user_message: str) -> str:
        """Принятие решения о следующем шаге."""
        # Логика для принятия решения о следующем шаге
        sys_prompt = MAIN_SYS_PROMPT.format(
            position=self.position,
            chat_context=self.chat_history,
            number_of_tasks=self.number_of_tasks,
        )
        res = make_request(
            model_name=UNIV_MODEL, main_mes=user_message, system_mes=sys_prompt
        )
        return res

    def send_message(self, message: str) -> None:

        self.chat_history.append(f"/system message: str\n{message}")
        return message

    def choose_code_task(self, context) -> str:
        """Выбор задачи по программированию."""
        sys_prompt = CODE_SYS_PROMPT.format(
            position=self.position,
        )
        res = make_request(
            model_name=CODE_MODEL, main_mes=context, system_mes=sys_prompt
        )
        self.chat_history.append(f"/generated code for user: str\n{res}")
        return res

    def analyze_code(self, context: str) -> dict:
        """Анализ кода."""
        prompt = CODE_ANALYSIS_PROMPT.format(position=self.position)
        res = make_request(system_mes=prompt, model_name=UNIV_MODEL, main_mes=context)
        self.chat_history.append(f"(!responce from analyze code system: str) Дальше код не анализируй\n{res}")
        return res

    def analyze_answer(self, context: str) -> dict:
        """Анализ ответа."""
        prompt = QUESTION_ANALYSIS_PROMPT.format(position=self.position)
        res = make_request(system_mes=prompt, model_name=UNIV_MODEL, main_mes=context)
        self.chat_history.append(f"/responce from question code system: str\n{res}")
        return res

    def make_report(self) -> dict:
        """Создание отчета."""
        prompt = REPORT_PROMPT.format(candidate_name=self.candidate_name)
        res = make_request(
            system_mes=prompt, model_name=UNIV_MODEL, main_mes=self.chat_history
        )
        # Нужно создать ссылку на гугл док и вернуть ее.
        return {"google_doc_url": res}
