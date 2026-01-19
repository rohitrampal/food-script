"""
Pydantic schemas for food API
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime


class Macronutrients(BaseModel):
    """Macronutrients schema"""
    calories: float = Field(..., ge=0, description="Calories")
    protein: float = Field(..., ge=0, description="Protein in grams")
    carbohydrates: float = Field(..., ge=0, description="Carbohydrates in grams")
    fats: float = Field(..., ge=0, description="Fats in grams")


class CategoryInfo(BaseModel):
    """Category information schema"""
    id: int
    name: str
    name_hindi: Optional[str] = None


class FoodResponse(BaseModel):
    """Food item response schema"""
    id: int
    name: str
    name_hindi: Optional[str] = None
    description: Optional[str] = None
    description_hindi: Optional[str] = None
    category: CategoryInfo
    image_url: Optional[str] = None
    macronutrients: Macronutrients
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    
    class Config:
        from_attributes = True


class FoodListResponse(BaseModel):
    """Paginated food list response schema"""
    items: List[FoodResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class CategoryResponse(BaseModel):
    """Category response schema"""
    id: int
    name: str
    name_hindi: Optional[str] = None
    food_count: Optional[int] = None


class PaginationParams(BaseModel):
    """Pagination parameters"""
    page: int = Field(1, ge=1, description="Page number (1-indexed)")
    page_size: int = Field(20, ge=1, le=100, description="Items per page")
    
    @validator("page_size")
    def validate_page_size(cls, v):
        if v > 100:
            raise ValueError("page_size cannot exceed 100")
        return v
