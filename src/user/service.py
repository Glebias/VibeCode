from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from .model import User
from .repository import UserRepository
from .schemas import UserCreate, UserUpdate


class UserService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)

    async def get(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return await self.repo.get(user_id)

    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        return await self.repo.get_by_email(email)

    async def list(self, skip: int = 0, limit: int = 100) -> list[User]:
        """List users with pagination"""
        users = await self.repo.list(skip, limit)
        return list(users)

    async def create(self, user_data: UserCreate) -> User:
        """Create new user"""
        data = user_data.model_dump()
        # В реальном приложении здесь должно быть хеширование пароля
        return await self.repo.create(data)

    async def update(self, user_id: int, update_data: UserUpdate) -> Optional[User]:
        """Update user"""
        user = await self.repo.get(user_id)
        if not user:
            return None
        data = update_data.model_dump(exclude_unset=True)
        # Обновляем пароль только если он предоставлен
        if "password" not in data or not data["password"]:
            data.pop("password", None)
        return await self.repo.update(user, data)

    async def delete(self, user_id: int) -> bool:
        """Delete user"""
        user = await self.repo.get(user_id)
        if not user:
            return False
        await self.repo.delete(user)
        return True
