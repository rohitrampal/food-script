"""
API routes
"""

from fastapi import APIRouter
from .food import router as food_router

api_router = APIRouter()
api_router.include_router(food_router, prefix="/foods", tags=["foods"])
