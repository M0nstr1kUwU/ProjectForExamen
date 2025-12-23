from fastapi import APIRouter

from core.app.api import router as api_router

router = APIRouter()

router.include_router(api_router, prefix="/api")
