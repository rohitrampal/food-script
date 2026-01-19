"""
Script to collect food data from various sources
"""

import sys
import os
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy.orm import Session
from app.database import SessionLocal, init_db
from app.services.data_collector import DataCollector

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def main():
    """Main data collection function"""
    # Initialize database
    init_db()
    
    # Create database session
    db: Session = SessionLocal()
    
    try:
        collector = DataCollector(db)
        
        # Try to collect from Edamam API (if credentials provided)
        edamam_app_id = os.getenv("EDAMAM_APP_ID")
        edamam_app_key = os.getenv("EDAMAM_APP_KEY")
        
        if edamam_app_id and edamam_app_key:
            logger.info("Collecting data from Edamam API...")
            count = collector.collect_from_edamam(edamam_app_id, edamam_app_key)
            logger.info(f"Collected {count} items from Edamam")
        else:
            logger.info("Edamam credentials not found, using sample data...")
        
        # Always add sample data for development
        logger.info("Adding sample data...")
        sample_count = collector.collect_sample_data()
        logger.info(f"Added {sample_count} sample items")
        
        logger.info("Data collection completed successfully!")
        
    except Exception as e:
        logger.error(f"Error during data collection: {e}", exc_info=True)
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
