from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column
from database.entities.base import Base
from datetime import datetime
from enums.common import Gender


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)

    login: Mapped[str] = mapped_column(nullable=False, unique=True)
    password: Mapped[str] = mapped_column(nullable=False)

    username: Mapped[str] = mapped_column(nullable=False, unique=True, index=True)
    email: Mapped[str] = mapped_column(nullable=False)

    first_name: Mapped[str] = mapped_column(nullable=False)
    last_name: Mapped[str] = mapped_column(nullable=False)
    gender: Mapped[Gender] = mapped_column(nullable=False)
    date_of_birth: Mapped[datetime] = mapped_column(nullable=False)

    is_blocked: Mapped[bool] = mapped_column(nullable=False, default=False)
    is_archived: Mapped[bool] = mapped_column(nullable=False, default=False)

    creation_date: Mapped[datetime] = mapped_column(nullable=False, index=True, server_default=func.now())
    updated_date: Mapped[datetime] = mapped_column(nullable=False, index=True, server_default=func.now(), server_onupdate=func.now())