from sqlalchemy import Column, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship

from src.core.model import BaseModel

# Association table для связи многие-ко-многим User-Company
company_user = Table(
    "company_user",
    BaseModel.metadata,
    Column("company_id", Integer, ForeignKey("companies.id"), primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
)


class User(BaseModel):
    __tablename__ = "users"

    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    full_name = Column(String(100))
    hashed_password = Column(String(255))
    role = Column(String(20), default="user")

    tasks = relationship("Task", back_populates="user")
    applications = relationship("Application", back_populates="user")
    companies = relationship("Company", secondary=company_user, back_populates="users")

    def __repr__(self) -> str:
        return f"User(id={self.id}, username='{self.username}', email='{self.email}')"
