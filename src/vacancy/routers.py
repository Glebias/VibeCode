from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_db

from .model import Vacancy as VacancyModel
from .schemas import Vacancy, VacancyCreate, VacancyList
from .service import VacancyService

router = APIRouter(prefix="/vacancies", tags=["Vacancies"])


@router.post(
    "/",
    response_model=Vacancy,
    status_code=status.HTTP_201_CREATED,
    summary="Create new vacancy",
)
async def create_vacancy(
    vacancy_data: VacancyCreate, db: AsyncSession = Depends(get_db)
):
    """Create a new vacancy"""
    try:
        service = VacancyService(db)
        created = await service.create(vacancy_data)
        return Vacancy.model_validate(created.__dict__)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)
        )


@router.get(
    "/",
    response_model=VacancyList,
    summary="Get all vacancies",
    response_description="List of vacancies with count",
)
async def get_all_vacancies(
    skip: int = 0,
    limit: int = 100,
    level: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    """Get paginated and filtered list of vacancies"""
    try:
        service = VacancyService(db)
        vacancies = await service.get_all(skip=skip, limit=limit, level=level)
        return VacancyList(
            vacancies=[Vacancy.model_validate(v.__dict__) for v in vacancies],
            count=len(vacancies),
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get vacancies: {str(e)}",
        )
