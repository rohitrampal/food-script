"""
Food data models
"""

from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class Category(Base):
    """Food category model"""
    __tablename__ = "categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    name_hindi = Column(String(100), nullable=True)  # Hindi translation
    created_at = Column(DateTime, default=datetime.utcnow)
    
    foods = relationship("Food", back_populates="category")
    
    def __repr__(self):
        return f"<Category(id={self.id}, name={self.name})>"


class Food(Base):
    """Food item model"""
    __tablename__ = "foods"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    name_hindi = Column(String(200), nullable=True)  # Hindi translation
    description = Column(Text, nullable=True)
    description_hindi = Column(Text, nullable=True)  # Hindi translation
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False, index=True)
    image_url = Column(String(500), nullable=True)
    calories = Column(Float, nullable=False, default=0.0)
    protein = Column(Float, nullable=False, default=0.0)  # grams
    carbohydrates = Column(Float, nullable=False, default=0.0)  # grams
    fats = Column(Float, nullable=False, default=0.0)  # grams
    source = Column(String(100), nullable=True)  # API source identifier
    external_id = Column(String(100), nullable=True)  # External API ID for deduplication
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    category = relationship("Category", back_populates="foods")
    
    # Indexes for better query performance
    __table_args__ = (
        Index("idx_food_category", "category_id"),
        Index("idx_food_external", "source", "external_id"),
    )
    
    def __repr__(self):
        return f"<Food(id={self.id}, name={self.name}, category_id={self.category_id})>"
    
    def to_dict(self):
        """Convert food object to dictionary"""
        return {
            "id": self.id,
            "name": self.name,
            "name_hindi": self.name_hindi,
            "description": self.description,
            "description_hindi": self.description_hindi,
            "category": {
                "id": self.category.id,
                "name": self.category.name,
                "name_hindi": self.category.name_hindi
            },
            "image_url": self.image_url,
            "macronutrients": {
                "calories": self.calories,
                "protein": self.protein,
                "carbohydrates": self.carbohydrates,
                "fats": self.fats
            },
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
