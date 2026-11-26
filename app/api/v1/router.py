from fastapi import APIRouter

from app.api.v1.routes import ask, documents, health, search

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(documents.router, tags=["documents"])
api_router.include_router(search.router, tags=["search"])
api_router.include_router(ask.router, tags=["ask"])
