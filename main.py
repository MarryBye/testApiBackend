from fastapi import FastAPI, APIRouter

from routes import v1_router

app = FastAPI()

app.include_router(v1_router)
