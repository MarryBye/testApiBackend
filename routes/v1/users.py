from fastapi import APIRouter, Depends
from services.users import UsersService
from schemas.common import UserSchema, CreateUserSchema, UpdateUserSchema, AuthUserSchema

from sqlalchemy.ext.asyncio import AsyncSession
from utils.depends import Dependants

router = APIRouter()

@router.post("/users/auth")
async def auth_user(
        data: AuthUserSchema,
        session: AsyncSession = Depends(Dependants.database_session)
) -> UserSchema:
    data = await UsersService.authenticate(session, data)
    return data

@router.post("/users")
async def create_user(
        data: CreateUserSchema,
        session: AsyncSession = Depends(Dependants.database_session)
) -> UserSchema:
    data = await UsersService.create(session, data)
    return data

@router.get("/users")
async def get_users(
        session: AsyncSession = Depends(Dependants.database_session)
) -> list[UserSchema]:
    data = await UsersService.get_all(session)
    return data

@router.get("/users/{user_id}")
async def get_user(
        user_id: int,
        session: AsyncSession = Depends(Dependants.database_session)
) -> UserSchema:
    data = await UsersService.get_one(session, user_id)
    return data

@router.put("/users/{user_id}")
async def update_user(
        schema: UpdateUserSchema,
        user_id: int,
        session: AsyncSession = Depends(Dependants.database_session)
) -> UserSchema:
    data = await UsersService.update(session, user_id, schema)
    return data

@router.delete("/users/{user_id}")
async def delete_user(
        user_id: int,
        session: AsyncSession = Depends(Dependants.database_session)
) -> UserSchema:
    data = await UsersService.delete(session, user_id)
    return data