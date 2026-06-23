from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    chat,
    database,
    documents,
    health,
)

api_router = APIRouter()

api_router.include_router(
    health.router,
    prefix="/health",
    tags=["Health"],
)

api_router.include_router(
    database.router,
    prefix="/database",
    tags=["Database"],
)

api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Authentication"],
)

api_router.include_router(
    documents.router,
    prefix="/documents",
    tags=["Documents"],
)

api_router.include_router(
    chat.router,
    prefix="/chat",
    tags=["Chat"],
)