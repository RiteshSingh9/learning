from fastapi import APIRouter

from tasks.api.v1.routers import tasks

api_v1_router = APIRouter()
api_v1_router.include_router(tasks.router)
