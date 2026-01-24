from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column
from database.entities.base import Base
from datetime import datetime
from enums.common import Gender


class Users(Base):
    __tablename__ = "users"
    __table_args__ = {
        "schema": "private",
    }

    id: Mapped[int] = mapped_column(primary_key=True)

    login: Mapped[str] = mapped_column(unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    username: Mapped[str] = mapped_column(unique=True, nullable=False)

    first_name: Mapped[str] = mapped_column(nullable=False)
    last_name: Mapped[str] = mapped_column(nullable=False)
    date_of_birth: Mapped[datetime] = mapped_column(nullable=False)
    gender: Mapped[Gender] = mapped_column(nullable=False)

    phone: Mapped[str] = mapped_column(nullable=False)

    created_at: Mapped[datetime] = mapped_column(nullable=False, server_default=func.now())
    changed_at: Mapped[datetime] = mapped_column(nullable=False, server_default=func.now())

class UsersView(Base):
    __tablename__ = "users_view"
    __table_args__ = {
        "schema": "public",
    }

    id: Mapped[int] = mapped_column(primary_key=True)

    username: Mapped[str] = mapped_column(unique=True, nullable=False)

    first_name: Mapped[str] = mapped_column(nullable=False)
    last_name: Mapped[str] = mapped_column(nullable=False)
    date_of_birth: Mapped[datetime] = mapped_column(nullable=False)
    gender: Mapped[Gender] = mapped_column(nullable=False)

    phone: Mapped[str] = mapped_column(nullable=False)

    created_at: Mapped[datetime] = mapped_column(nullable=False, server_default=func.now())
    changed_at: Mapped[datetime] = mapped_column(nullable=False, server_default=func.now())