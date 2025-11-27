from sqlalchemy import JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.core.model import BaseModel


class Vacancy(BaseModel):
    __tablename__ = "vacancies"

    title: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)

    # Список вопросов (list[str])
    questions: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    num_of_tasks: Mapped[int] = mapped_column(nullable=False, default=0)
