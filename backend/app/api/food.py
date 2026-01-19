"""
Food API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
import math

from app.database import get_db
from app.services.food_service import FoodService
from app.schemas.food import (
    FoodResponse,
    FoodListResponse,
    CategoryResponse,
    PaginationParams
)

router = APIRouter()


@router.get("/", response_model=FoodListResponse)
def get_foods(
    category_id: Optional[int] = Query(None, description="Filter by category ID"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db)
):
    """
    Get paginated list of foods
    
    - **category_id**: Optional filter by category
    - **page**: Page number (1-indexed)
    - **page_size**: Number of items per page (max 100)
    """
    pagination = PaginationParams(page=page, page_size=page_size)
    foods, total = FoodService.get_foods(db, category_id, pagination)
    
    total_pages = math.ceil(total / pagination.page_size) if total > 0 else 0
    
    return FoodListResponse(
        items=[FoodResponse.model_validate(food.to_dict()) for food in foods],
        total=total,
        page=pagination.page,
        page_size=pagination.page_size,
        total_pages=total_pages
    )


@router.get("/{food_id}", response_model=FoodResponse)
def get_food(food_id: int, db: Session = Depends(get_db)):
    """
    Get food details by ID
    """
    food = FoodService.get_food_by_id(db, food_id)
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    return FoodResponse.model_validate(food.to_dict())


@router.get("/categories/all", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    """
    Get all categories with food counts
    """
    categories = FoodService.get_categories(db)
    result = []
    for category in categories:
        food_count = len(category.foods) if category.foods else 0
        result.append(CategoryResponse(
            id=category.id,
            name=category.name,
            name_hindi=category.name_hindi,
            food_count=food_count
        ))
    return result


@router.get("/categories/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    """
    Get category details by ID
    """
    category = FoodService.get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    food_count = len(category.foods) if category.foods else 0
    return CategoryResponse(
        id=category.id,
        name=category.name,
        name_hindi=category.name_hindi,
        food_count=food_count
    )
