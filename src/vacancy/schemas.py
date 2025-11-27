from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class VacancyBase(BaseModel):
    title: str
    description: Optional[str] = None
    questions: List[str]
    num_of_tasks: int


class VacancyCreate(VacancyBase):
    pass


class VacancyUpdate(VacancyBase):
    pass


class Vacancy(VacancyBase):
    id: int

    class Config:
        from_attributes = True


class VacancyList(BaseModel):
    vacancies: List[Vacancy]
    count: int
