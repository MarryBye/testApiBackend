from sqlalchemy.ext.asyncio import AsyncSession
from repositories.users import UsersRepository
from schemas.common import CreateUserSchema, UpdateUserSchema, AuthUserSchema


class UsersService:
    @staticmethod
    async def authenticate(session: AsyncSession, data: AuthUserSchema):
        result = None
        try:
            result = await UsersRepository.authenticate(session, data)
        except Exception as e:
            print(e)
        finally:
            return result

    @staticmethod
    async def get_all(session: AsyncSession):
        result = None
        try:
            result = await UsersRepository.get_users(session)
        except Exception as e:
            print(e)
        finally:
            return result

    @staticmethod
    async def get_one(session: AsyncSession, user_id: int):
        result = None
        try:
            result = await UsersRepository.get_user(session, user_id)
        except Exception as e:
            print(e)
        finally:
            return result

    @staticmethod
    async def create(session: AsyncSession, data: CreateUserSchema):
        result = None
        try:
            result = await UsersRepository.create_user(session, data)
        except Exception as e:
            print(e)
        finally:
            return result

    @staticmethod
    async def update(session: AsyncSession, user_id: int, data: UpdateUserSchema):
        result = None
        try:
            result = await UsersRepository.update_user(session, user_id, data)
        except Exception as e:
            print(e)
        finally:
            return result

    @staticmethod
    async def delete(session: AsyncSession, user_id: int):
        result = None
        try:
            result = await UsersRepository.delete_user(session, user_id)
        except Exception as e:
            print(e)
        finally:
            return result