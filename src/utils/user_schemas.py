from typing import Optional

from pydantic import BaseModel

from src.vacancy.schemas import VacancyBase


class UserBase(BaseModel):
    fullName: str


class UserCreate(UserBase):
    pass


class UserUpdate(UserBase):
    pass


class User(UserBase):
    id: int

    class Config:
        from_attributes = True


class StartChat(User, VacancyBase):
    pass
