from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_async_session

from .schemas import User, UserCreate
from .service import UserService

router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "/",
    response_model=User,
    status_code=status.HTTP_201_CREATED,
    summary="Create new user",
)
async def create_user(
    user_data: UserCreate, db: AsyncSession = Depends(get_async_session)
):
    """Create a new user account"""
    try:
        service = UserService(db)
        return await service.create(user_data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)
        )


@router.get("/{user_id}", response_model=User, summary="Get user by ID")
async def get_user(user_id: int, db: AsyncSession = Depends(get_async_session)):
    """Get user details by ID"""
    service = UserService(db)
    user = await service.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user
