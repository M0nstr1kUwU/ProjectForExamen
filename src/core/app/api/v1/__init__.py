from fastapi import APIRouter

from .views import (
    users_router,
    admins_router,
    files_router,
    requests_router,
    auth_router,
)

router = APIRouter()

router.include_router(users_router, prefix="/users")
router.include_router(admins_router, prefix="/admins")
router.include_router(files_router, prefix="/files")
router.include_router(requests_router, prefix="/requests")
router.include_router(auth_router, prefix="/auth")
