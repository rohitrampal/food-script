# Food Data Aggregation - Backend

Backend API for food data aggregation application built with FastAPI and SQLite.

## Features

- RESTful API with pagination
- Category-based filtering
- Food data with images, descriptions, and macronutrients
- Multi-language support (English + Hindi)
- SQLite database with SQLAlchemy ORM
- Error handling and logging
- Data deduplication

## Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Environment Variables (Optional)

Create a `.env` file from `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` and add your Edamam API credentials if you want to use their API:
- Get credentials from https://developer.edamam.com/

### 3. Initialize Database and Collect Data

```bash
python scripts/collect_data.py
```

This will:
- Create the database schema
- Collect sample data (always runs)
- Optionally collect from Edamam API if credentials are provided

### 4. Run the API Server

```bash
python -m app.main
```

Or using uvicorn directly:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## API Endpoints

### Get Foods (Paginated)
```
GET /api/foods/
Query Parameters:
  - category_id (optional): Filter by category ID
  - page (default: 1): Page number
  - page_size (default: 20, max: 100): Items per page
```

### Get Food by ID
```
GET /api/foods/{food_id}
```

### Get All Categories
```
GET /api/foods/categories/all
```

### Get Category by ID
```
GET /api/foods/categories/{category_id}
```

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── food.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   └── food.py
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   ├── food_service.py
│   │   └── data_collector.py
│   └── api/                 # API routes
│       ├── __init__.py
│       └── food.py
├── scripts/
│   └── collect_data.py      # Data collection script
├── requirements.txt
├── .env.example
└── README.md
```

## Database Schema

### Categories Table
- `id`: Primary key
- `name`: Category name (English)
- `name_hindi`: Category name (Hindi)
- `created_at`: Timestamp

### Foods Table
- `id`: Primary key
- `name`: Food name (English)
- `name_hindi`: Food name (Hindi)
- `description`: Food description (English)
- `description_hindi`: Food description (Hindi)
- `category_id`: Foreign key to categories
- `image_url`: Image URL
- `calories`: Calories per serving
- `protein`: Protein in grams
- `carbohydrates`: Carbohydrates in grams
- `fats`: Fats in grams
- `source`: Data source identifier
- `external_id`: External API ID for deduplication
- `created_at`: Timestamp
- `updated_at`: Timestamp

## Development

### Adding New Data Sources

1. Add a new method to `DataCollector` class in `app/services/data_collector.py`
2. Implement the data fetching logic
3. Map the data to the Food model
4. Call the method from `collect_data.py`

### Extending the API

1. Add new endpoints in `app/api/food.py` or create new route files
2. Add corresponding schemas in `app/schemas/`
3. Add business logic in `app/services/`
