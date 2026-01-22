from fastapi import APIRouter, Depends, HTTPException
from services.users import UsersService
from schemas.common import UserSchema, CreateUserSchema, UpdateUserSchema

from sqlalchemy.ext.asyncio import AsyncSession
from utils.depends import Dependants

router = APIRouter()

@router.get("/test")
async def test(db: AsyncSession = Depends(Dependants.database_session)) -> None:
    data = await UsersService.test(db)
    return data

@router.post("/users")
async def create_user(schema: CreateUserSchema, db: AsyncSession = Depends(Dependants.database_session)) -> UserSchema:
    data = await UsersService.create(db, schema)
    return data

@router.get("/users")
async def get_users(db: AsyncSession = Depends(Dependants.database_session)) -> list[UserSchema]:
    data = await UsersService.all(db)
    return data

@router.get("/users/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(Dependants.database_session)) -> UserSchema:
    data = await UsersService.get(db, user_id)
    return data

@router.put("/users/{user_id}")
async def update_user(schema: UpdateUserSchema, user_id: int, db: AsyncSession = Depends(Dependants.database_session)) -> UserSchema:
    data = await UsersService.update(db, user_id, schema)
    return data

@router.delete("/users/{user_id}")
async def delete_user(user_id: int, db: AsyncSession = Depends(Dependants.database_session)) -> UserSchema:
    data = await UsersService.delete(db, user_id)
    return data