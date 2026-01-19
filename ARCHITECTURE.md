# Architecture Overview

## System Architecture

```
┌─────────────────┐
│   Frontend       │
│  (Vanilla JS)    │
│  Port: 8080      │
└────────┬─────────┘
         │ HTTP/REST
         │
┌────────▼─────────┐
│   Backend API    │
│   (FastAPI)      │
│   Port: 8000     │
└────────┬─────────┘
         │
┌────────▼─────────┐
│   Database       │
│   (SQLite)       │
└──────────────────┘
```

## Backend Architecture

### Layer Structure

```
┌─────────────────────────────────────┐
│         API Layer (FastAPI)         │
│  - Route handlers                   │
│  - Request validation               │
│  - Response formatting              │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Service Layer                  │
│  - Business logic                   │
│  - Data processing                  │
│  - External API integration         │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Data Access Layer              │
│  - SQLAlchemy ORM                   │
│  - Database models                  │
│  - Query optimization               │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Database (SQLite)             │
└─────────────────────────────────────┘
```

### Key Components

#### 1. Models (`app/models/`)
- **Food**: Main food item model with all attributes
- **Category**: Food category model
- Relationships: One-to-Many (Category → Foods)

#### 2. Schemas (`app/schemas/`)
- **Pydantic models** for request/response validation
- Type safety and automatic API documentation
- Input validation and serialization

#### 3. Services (`app/services/`)
- **FoodService**: Business logic for food operations
  - Pagination
  - Filtering
  - CRUD operations
  
- **DataCollector**: External data integration
  - API clients (Edamam)
  - Data transformation
  - Deduplication logic

#### 4. API Routes (`app/api/`)
- RESTful endpoints
- Query parameter handling
- Error handling
- CORS configuration

## Frontend Architecture

### Component Structure

```
┌─────────────────────────────────────┐
│         Presentation Layer         │
│  - HTML structure                   │
│  - CSS styling                      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      Application Logic (app.js)      │
│  - State management                 │
│  - DOM manipulation                 │
│  - Event handling                   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      API Client (api.js)            │
│  - HTTP requests                    │
│  - Error handling                   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      i18n (i18n.js)                 │
│  - Language management               │
│  - Translation logic                 │
└──────────────────────────────────────┘
```

### Key Features

1. **Mobile-First Design**
   - Responsive breakpoints: 768px, 1024px, 1440px
   - Touch-friendly interactions
   - Optimized for small screens

2. **Internationalization**
   - Language toggle (English/Hindi)
   - Persistent language preference
   - Dynamic content translation

3. **Performance**
   - Lazy image loading
   - Efficient DOM updates
   - Minimal JavaScript bundle

4. **Accessibility**
   - Semantic HTML
   - ARIA labels
   - Keyboard navigation
   - Screen reader support

## Data Flow

### Loading Foods

```
User Action
    ↓
app.js: loadFoods()
    ↓
api.js: getFoods()
    ↓
HTTP GET /api/foods/
    ↓
Backend: FoodService.get_foods()
    ↓
Database Query
    ↓
Response with pagination
    ↓
app.js: renderFoods()
    ↓
DOM Update
```

### Adding New Food

```
Data Collector Script
    ↓
DataCollector.collect_from_edamam()
    ↓
API Request to Edamam
    ↓
Data Transformation
    ↓
FoodService.create_food()
    ↓
Database Insert
    ↓
Deduplication Check
```

## Database Schema

### Categories Table
```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    name_hindi VARCHAR(100),
    created_at DATETIME
);
```

### Foods Table
```sql
CREATE TABLE foods (
    id INTEGER PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    name_hindi VARCHAR(200),
    description TEXT,
    description_hindi TEXT,
    category_id INTEGER NOT NULL,
    image_url VARCHAR(500),
    calories FLOAT NOT NULL DEFAULT 0,
    protein FLOAT NOT NULL DEFAULT 0,
    carbohydrates FLOAT NOT NULL DEFAULT 0,
    fats FLOAT NOT NULL DEFAULT 0,
    source VARCHAR(100),
    external_id VARCHAR(100),
    created_at DATETIME,
    updated_at DATETIME,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE INDEX idx_food_category ON foods(category_id);
CREATE INDEX idx_food_external ON foods(source, external_id);
```

## API Design

### RESTful Principles

- **Resources**: `/api/foods/`, `/api/foods/{id}`
- **Collections**: `/api/foods/categories/all`
- **Filtering**: Query parameters (`?category_id=1`)
- **Pagination**: Query parameters (`?page=1&page_size=20`)

### Response Format

```json
{
  "items": [...],
  "total": 100,
  "page": 1,
  "page_size": 20,
  "total_pages": 5
}
```

## Security Considerations

1. **Input Validation**: Pydantic schemas validate all inputs
2. **SQL Injection**: SQLAlchemy ORM prevents SQL injection
3. **CORS**: Configured for frontend access
4. **Error Handling**: Generic error messages to prevent information leakage

## Scalability Considerations

### Current (MVP)
- SQLite database (suitable for < 100K records)
- Single server deployment
- In-memory state management

### Production Enhancements
- **Database**: Migrate to PostgreSQL
- **Caching**: Redis for frequently accessed data
- **CDN**: For static assets and images
- **Load Balancing**: Multiple API instances
- **Search**: Elasticsearch for full-text search
- **Monitoring**: Application performance monitoring

## Extension Points

1. **New Data Sources**: Add methods to `DataCollector`
2. **New API Endpoints**: Add routes to `app/api/`
3. **New Features**: Extend services and schemas
4. **New Languages**: Add translations to `i18n.js`
5. **Authentication**: Add auth middleware
6. **Search**: Add search service and endpoint

## Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: ORM for database operations
- **Pydantic**: Data validation
- **Uvicorn**: ASGI server

### Frontend
- **Vanilla JavaScript**: No framework dependencies
- **CSS3**: Modern styling with CSS Grid and Flexbox
- **HTML5**: Semantic markup

### Database
- **SQLite**: Lightweight, file-based database

## Development Workflow

1. **Backend Development**
   - Modify models in `app/models/`
   - Add business logic in `app/services/`
   - Create API endpoints in `app/api/`
   - Test with Swagger UI

2. **Frontend Development**
   - Update HTML structure
   - Modify styles in `css/styles.css`
   - Add functionality in `js/app.js`
   - Test in browser

3. **Data Collection**
   - Add new collector methods
   - Run `scripts/collect_data.py`
   - Verify data in database

## Testing Strategy (Future)

- **Unit Tests**: Test individual functions
- **Integration Tests**: Test API endpoints
- **E2E Tests**: Test full user workflows
- **Performance Tests**: Load testing

---

This architecture is designed for maintainability, scalability, and extensibility.
