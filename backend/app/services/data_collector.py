"""
Data collection service - fetches food data from APIs
"""

import requests
import logging
import time
from typing import List, Dict, Optional
from sqlalchemy.orm import Session
from app.services.food_service import FoodService
from app.models.food import Category

logger = logging.getLogger(__name__)


class DataCollector:
    """Service for collecting food data from external sources"""
    
    def __init__(self, db: Session):
        self.db = db
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "FoodDataAggregator/1.0 (Educational Purpose)"
        })
        self.retry_delay = 2  # seconds
        self.max_retries = 3
    
    def _make_request(self, url: str, params: Optional[Dict] = None) -> Optional[requests.Response]:
        """
        Make HTTP request with retry logic
        """
        for attempt in range(self.max_retries):
            try:
                response = self.session.get(url, params=params, timeout=10)
                response.raise_for_status()
                return response
            except requests.exceptions.RequestException as e:
                logger.warning(f"Request failed (attempt {attempt + 1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (attempt + 1))
                else:
                    logger.error(f"Failed to fetch {url} after {self.max_retries} attempts")
                    return None
        return None
    
    def collect_from_edamam(self, app_id: str, app_key: str, query: str = "food", limit: int = 50) -> int:
        """
        Collect food data from Edamam Food Database API
        Note: Requires API credentials from https://developer.edamam.com/
        """
        if not app_id or not app_key:
            logger.warning("Edamam API credentials not provided, skipping...")
            return 0
        
        base_url = "https://api.edamam.com/api/food-database/v2/parser"
        params = {
            "app_id": app_id,
            "app_key": app_key,
            "q": query,
            "limit": limit
        }
        
        response = self._make_request(base_url, params)
        if not response:
            return 0
        
        try:
            data = response.json()
            count = 0
            
            for item in data.get("hints", []):
                food_data = item.get("food", {})
                nutrients = food_data.get("nutrients", {})
                
                # Map to our category (simplified - in production, use better categorization)
                category_name = self._categorize_food(food_data.get("label", ""))
                category = FoodService.get_or_create_category(self.db, category_name)
                
                # Check for duplicates
                external_id = food_data.get("foodId")
                if external_id and FoodService.food_exists(self.db, "edamam", external_id):
                    continue
                
                # Create food item
                try:
                    FoodService.create_food(
                        db=self.db,
                        name=food_data.get("label", "Unknown"),
                        category_id=category.id,
                        calories=nutrients.get("ENERC_KCAL", 0),
                        protein=nutrients.get("PROCNT", 0),
                        carbohydrates=nutrients.get("CHOCDF", 0),
                        fats=nutrients.get("FAT", 0),
                        image_url=food_data.get("image"),
                        source="edamam",
                        external_id=external_id
                    )
                    count += 1
                except Exception as e:
                    logger.error(f"Error creating food item: {e}")
                    continue
            
            self.db.commit()
            logger.info(f"Collected {count} items from Edamam")
            return count
            
        except Exception as e:
            logger.error(f"Error processing Edamam response: {e}")
            return 0
    
    def collect_sample_data(self) -> int:
        """
        Collect sample food data (fallback when APIs are not available)
        This creates realistic sample data for development/testing
        """
        sample_foods = [
            {
                "name": "Grilled Chicken Breast",
                "name_hindi": "ग्रिल्ड चिकन ब्रेस्ट",
                "category": "Main Course",
                "category_hindi": "मुख्य व्यंजन",
                "description": "Lean protein source, perfect for muscle building",
                "description_hindi": "दुबला प्रोटीन स्रोत, मांसपेशियों के निर्माण के लिए आदर्श",
                "calories": 231,
                "protein": 43.5,
                "carbohydrates": 0,
                "fats": 5.0,
                "image_url": "https://images.unsplash.com/photo-1532550907401-a500c9a5505c?w=400"
            },
            {
                "name": "Brown Rice Bowl",
                "name_hindi": "ब्राउन राइस बाउल",
                "category": "Main Course",
                "category_hindi": "मुख्य व्यंजन",
                "description": "Whole grain rice with vegetables",
                "description_hindi": "सब्जियों के साथ साबुत अनाज चावल",
                "calories": 216,
                "protein": 5.0,
                "carbohydrates": 45.0,
                "fats": 1.8,
                "image_url": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400"
            },
            {
                "name": "Greek Yogurt with Berries",
                "name_hindi": "बेरीज के साथ ग्रीक योगर्ट",
                "category": "Breakfast",
                "category_hindi": "नाश्ता",
                "description": "High protein breakfast with fresh berries",
                "description_hindi": "ताज़े बेरीज के साथ उच्च प्रोटीन नाश्ता",
                "calories": 150,
                "protein": 15.0,
                "carbohydrates": 20.0,
                "fats": 2.0,
                "image_url": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=400"
            },
            {
                "name": "Avocado Toast",
                "name_hindi": "एवोकैडो टोस्ट",
                "category": "Breakfast",
                "category_hindi": "नाश्ता",
                "description": "Whole grain toast with mashed avocado",
                "description_hindi": "मैश किए हुए एवोकैडो के साथ साबुत अनाज टोस्ट",
                "calories": 250,
                "protein": 6.0,
                "carbohydrates": 28.0,
                "fats": 12.0,
                "image_url": "https://images.unsplash.com/photo-1541519227354-08fa5d50c44d?w=400"
            },
            {
                "name": "Quinoa Salad",
                "name_hindi": "क्विनोआ सलाद",
                "category": "Main Course",
                "category_hindi": "मुख्य व्यंजन",
                "description": "Protein-rich quinoa with mixed vegetables",
                "description_hindi": "मिश्रित सब्जियों के साथ प्रोटीन युक्त क्विनोआ",
                "calories": 222,
                "protein": 8.0,
                "carbohydrates": 39.0,
                "fats": 4.0,
                "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400"
            },
            {
                "name": "Protein Smoothie",
                "name_hindi": "प्रोटीन स्मूदी",
                "category": "Beverages",
                "category_hindi": "पेय",
                "description": "Banana, protein powder, and almond milk",
                "description_hindi": "केला, प्रोटीन पाउडर, और बादाम का दूध",
                "calories": 280,
                "protein": 25.0,
                "carbohydrates": 35.0,
                "fats": 5.0,
                "image_url": "https://images.unsplash.com/photo-1553530666-ba11a7da3888?w=400"
            },
            {
                "name": "Chocolate Chip Cookies",
                "name_hindi": "चॉकलेट चिप कुकीज़",
                "category": "Desserts",
                "category_hindi": "मिठाई",
                "description": "Classic homemade chocolate chip cookies",
                "description_hindi": "क्लासिक घर का बना चॉकलेट चिप कुकीज़",
                "calories": 148,
                "protein": 2.0,
                "carbohydrates": 21.0,
                "fats": 6.0,
                "image_url": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=400"
            },
            {
                "name": "Mixed Nuts",
                "name_hindi": "मिश्रित मेवे",
                "category": "Snacks",
                "category_hindi": "स्नैक्स",
                "description": "Almonds, walnuts, and cashews",
                "description_hindi": "बादाम, अखरोट, और काजू",
                "calories": 607,
                "protein": 20.0,
                "carbohydrates": 21.0,
                "fats": 54.0,
                "image_url": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=400"
            },
            {
                "name": "Salmon Fillet",
                "name_hindi": "सैल्मन फिले",
                "category": "Main Course",
                "category_hindi": "मुख्य व्यंजन",
                "description": "Omega-3 rich salmon, grilled to perfection",
                "description_hindi": "ओमेगा-3 युक्त सैल्मन, पूर्णता के लिए ग्रिल्ड",
                "calories": 206,
                "protein": 34.0,
                "carbohydrates": 0,
                "fats": 7.0,
                "image_url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400"
            },
            {
                "name": "Oatmeal with Fruits",
                "name_hindi": "फलों के साथ दलिया",
                "category": "Breakfast",
                "category_hindi": "नाश्ता",
                "description": "Steel-cut oats with fresh fruits and honey",
                "description_hindi": "ताज़े फलों और शहद के साथ स्टील-कट ओट्स",
                "calories": 307,
                "protein": 11.0,
                "carbohydrates": 55.0,
                "fats": 5.0,
                "image_url": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?w=400"
            }
        ]
        
        count = 0
        for food_data in sample_foods:
            try:
                category = FoodService.get_or_create_category(
                    self.db,
                    food_data["category"],
                    food_data.get("category_hindi")
                )
                
                FoodService.create_food(
                    db=self.db,
                    name=food_data["name"],
                    name_hindi=food_data.get("name_hindi"),
                    category_id=category.id,
                    description=food_data.get("description"),
                    description_hindi=food_data.get("description_hindi"),
                    calories=food_data["calories"],
                    protein=food_data["protein"],
                    carbohydrates=food_data["carbohydrates"],
                    fats=food_data["fats"],
                    image_url=food_data.get("image_url"),
                    source="sample"
                )
                count += 1
            except Exception as e:
                logger.error(f"Error creating sample food: {e}")
                continue
        
        self.db.commit()
        logger.info(f"Created {count} sample food items")
        return count
    
    def _categorize_food(self, food_name: str) -> str:
        """
        Simple categorization logic (can be enhanced with ML/NLP)
        """
        name_lower = food_name.lower()
        
        breakfast_keywords = ["oatmeal", "cereal", "toast", "pancake", "waffle", "yogurt", "smoothie"]
        dessert_keywords = ["cookie", "cake", "pie", "ice cream", "pudding", "chocolate"]
        snack_keywords = ["nuts", "chips", "crackers", "trail mix"]
        beverage_keywords = ["juice", "smoothie", "coffee", "tea", "drink", "shake"]
        
        if any(kw in name_lower for kw in breakfast_keywords):
            return "Breakfast"
        elif any(kw in name_lower for kw in dessert_keywords):
            return "Desserts"
        elif any(kw in name_lower for kw in snack_keywords):
            return "Snacks"
        elif any(kw in name_lower for kw in beverage_keywords):
            return "Beverages"
        else:
            return "Main Course"
