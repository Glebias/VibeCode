from typing import Optional, Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from .model import Vacancy
from .repository import VacancyRepository
from .schemas import VacancyCreate, VacancyUpdate


class VacancyService:
    def __init__(self, db: AsyncSession):
        self.repo = VacancyRepository(db)

    async def get(self, vacancy_id: int) -> Optional[Vacancy]:
        return await self.repo.get(vacancy_id)

    async def get_all(
        self, skip: int = 0, limit: int = 100, level: Optional[str] = None
    ) -> Sequence[Vacancy]:
        return await self.repo.list(skip, limit, level)

    async def create(self, data: VacancyCreate) -> Vacancy:
        return await self.repo.create(data.model_dump())

    async def update(self, vacancy_id: int, data: VacancyUpdate) -> Optional[Vacancy]:
        vacancy = await self.repo.get(vacancy_id)
        if not vacancy:
            return None
        return await self.repo.update(vacancy, data.model_dump(exclude_unset=True))

    async def delete(self, vacancy_id: int) -> bool:
        vacancy = await self.repo.get(vacancy_id)
        if not vacancy:
            return False
        await self.repo.delete(vacancy)
        return True
