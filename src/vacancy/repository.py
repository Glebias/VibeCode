from typing import Optional, Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .model import Vacancy


class VacancyRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get(self, vacancy_id: int) -> Optional[Vacancy]:
        result = await self.db.execute(select(Vacancy).filter(Vacancy.id == vacancy_id))
        return result.scalar_one_or_none()

    async def list(
        self, skip: int = 0, limit: int = 100, level: Optional[str] = None
    ) -> Sequence[Vacancy]:
        query = select(Vacancy).offset(skip).limit(limit)
        if level:
            query = query.filter(Vacancy.level == level)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def create(self, vacancy_data: dict) -> Vacancy:
        vacancy = Vacancy(**vacancy_data)
        self.db.add(vacancy)
        await self.db.commit()
        await self.db.refresh(vacancy)
        return vacancy

    async def update(self, vacancy: Vacancy, update_data: dict) -> Vacancy:
        for field, value in update_data.items():
            setattr(vacancy, field, value)
        await self.db.commit()
        await self.db.refresh(vacancy)
        return vacancy

    async def delete(self, vacancy: Vacancy) -> None:
        await self.db.delete(vacancy)
        await self.db.commit()
