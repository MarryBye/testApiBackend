from sqlalchemy import func, select, insert, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from database.entities import Users
from schemas.common import CreateUserSchema, UpdateUserSchema, AuthUserSchema

class UsersRepository:
    @staticmethod
    async def authenticate(session: AsyncSession, data: AuthUserSchema):
        result = await session.execute(
            select(
                Users
            ).from_statement(
                func.authenticate(data.login, data.password)
            )
        )
        result = result.scalars().first()
        return result

    @staticmethod
    async def get_users(session: AsyncSession):
        result = await session.execute(
            select(
                Users
            )
        )
        result = result.scalars().all()
        return result

    @staticmethod
    async def get_user(session: AsyncSession, user_id: int):
        result = await session.execute(
            select(
                Users
            ).where(
                Users.id == user_id
            )
        )
        result = result.scalars().first()
        return result

    @staticmethod
    async def create_user(session: AsyncSession, data: CreateUserSchema):
        result = await session.execute(
            insert(
                Users
            ).values(
                login=data.login,
                password=data.password,
                username=data.username,
                first_name=data.first_name,
                last_name=data.last_name,
                date_of_birth=data.date_of_birth,
                gender=data.gender,
                phone=data.phone
            ).returning(
                Users
            )
        )

        await session.commit()

        result = result.scalars().first()
        return result

    @staticmethod
    async def update_user(session: AsyncSession, user_id: int, data: UpdateUserSchema):
        result = await session.execute(
            update(
                Users
            ).where(
                Users.id == user_id
            ).values(
                username=data.username,
                first_name=data.first_name,
                last_name=data.last_name,
                date_of_birth=data.date_of_birth,
                gender=data.gender,
                phone=data.phone
            ).returning(
                Users
            )
        )

        await session.commit()

        result = result.scalars().first()
        return result

    @staticmethod
    async def delete_user(session: AsyncSession, user_id: int):
        result = await session.execute(
            delete(
                Users
            ).where(
                Users.id == user_id
            ).returning(
                Users
            )
        )

        await session.commit()

        result = result.scalars().first()
        return result