"""
Food service - business logic for food operations
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, or_
from typing import Optional, List, Tuple
from app.models.food import Food, Category
from app.schemas.food import PaginationParams


class FoodService:
    """Service for food-related operations"""
    
    @staticmethod
    def get_foods(
        db: Session,
        category_id: Optional[int] = None,
        pagination: PaginationParams = PaginationParams()
    ) -> Tuple[List[Food], int]:
        """
        Get paginated list of foods, optionally filtered by category
        
        Returns:
            Tuple of (foods list, total count)
        """
        query = db.query(Food)
        
        # Filter by category if provided
        if category_id:
            query = query.filter(Food.category_id == category_id)
        
        # Get total count before pagination
        total = query.count()
        
        # Apply pagination
        offset = (pagination.page - 1) * pagination.page_size
        foods = query.order_by(Food.created_at.desc()).offset(offset).limit(pagination.page_size).all()
        
        return foods, total
    
    @staticmethod
    def get_food_by_id(db: Session, food_id: int) -> Optional[Food]:
        """Get food by ID"""
        return db.query(Food).filter(Food.id == food_id).first()
    
    @staticmethod
    def get_categories(db: Session) -> List[Category]:
        """Get all categories with food counts"""
        return db.query(Category).order_by(Category.name).all()
    
    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
        """Get category by ID"""
        return db.query(Category).filter(Category.id == category_id).first()
    
    @staticmethod
    def get_or_create_category(db: Session, name: str, name_hindi: Optional[str] = None) -> Category:
        """Get existing category or create new one"""
        category = db.query(Category).filter(Category.name == name).first()
        if not category:
            category = Category(name=name, name_hindi=name_hindi)
            db.add(category)
            db.commit()
            db.refresh(category)
        return category
    
    @staticmethod
    def create_food(
        db: Session,
        name: str,
        category_id: int,
        calories: float = 0.0,
        protein: float = 0.0,
        carbohydrates: float = 0.0,
        fats: float = 0.0,
        description: Optional[str] = None,
        description_hindi: Optional[str] = None,
        name_hindi: Optional[str] = None,
        image_url: Optional[str] = None,
        source: Optional[str] = None,
        external_id: Optional[str] = None
    ) -> Food:
        """Create a new food item"""
        food = Food(
            name=name,
            name_hindi=name_hindi,
            description=description,
            description_hindi=description_hindi,
            category_id=category_id,
            image_url=image_url,
            calories=calories,
            protein=protein,
            carbohydrates=carbohydrates,
            fats=fats,
            source=source,
            external_id=external_id
        )
        db.add(food)
        db.commit()
        db.refresh(food)
        return food
    
    @staticmethod
    def food_exists(db: Session, source: str, external_id: str) -> bool:
        """Check if food already exists based on source and external_id"""
        return db.query(Food).filter(
            Food.source == source,
            Food.external_id == external_id
        ).first() is not None
