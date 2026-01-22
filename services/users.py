from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, update, delete, func
from schemas.common import UserSchema, CreateUserSchema, UpdateUserSchema

import database.entities as models

class UsersService:
    @staticmethod
    async def test(session: AsyncSession):
        data = await session.execute(
            select(
                func.test_sql_func()
            )
        )
        return data.scalars().first()

    @staticmethod
    async def all(session: AsyncSession):
        data = await session.execute(
            select(
                models.User
            )
        )
        return data.scalars().all()

    @staticmethod
    async def get(session: AsyncSession, user_id: int):
        data = await session.execute(
            select(
                models.User
            ).where(
                models.User.id == user_id
            )
        )
        return data.scalars().first()

    @staticmethod
    async def create(session: AsyncSession, schema: CreateUserSchema):
        data = await session.execute(
            insert(
                models.User
            ).returning(
                models.User
            ).values(
                login=schema.login,
                email=schema.email,
                password=schema.password,
                first_name=schema.first_name,
                last_name=schema.last_name,
                age=schema.age,
                gender=schema.gender
            )
        )
        await session.commit()
        return data.scalars().first()

    @staticmethod
    async def update(session: AsyncSession, user_id: int, schema: UpdateUserSchema):
        data = await session.execute(
            update(
                models.User
            ).returning(
                models.User
            ).where(
                models.User.id == user_id
            ).values(
                age=schema.age
            )
        )
        await session.commit()
        return data.scalars().first()

    @staticmethod
    async def delete(session: AsyncSession, user_id: int):
        data = await session.execute(
            delete(
                models.User
            ).returning(
                models.User
            ).where(
                models.User.id == user_id
            )
        )
        await session.commit()
        return data.scalars().first()