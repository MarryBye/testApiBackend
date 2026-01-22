from fastapi import APIRouter

from routes.v1.users import router as users_router

v1_router = APIRouter(prefix="/api/v1")
v1_router.include_router(users_router)