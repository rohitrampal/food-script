# Food Data Aggregation Application

A production-quality MVP for aggregating and displaying food data with images, descriptions, and macronutrient information. Built with Python (FastAPI) backend and a mobile-first, responsive frontend with multi-language support (English + Hindi).

## 🎯 Features

### Backend
- ✅ RESTful API with FastAPI
- ✅ SQLite database with SQLAlchemy ORM
- ✅ Server-side pagination
- ✅ Category-based filtering
- ✅ Data collection from APIs (Edamam) and sample data
- ✅ Data deduplication
- ✅ Error handling and logging
- ✅ Multi-language support (English + Hindi)

### Frontend
- ✅ Mobile-first responsive design
- ✅ Multi-language support (English + Hindi) with i18n
- ✅ Category-wise food listing
- ✅ Pagination controls
- ✅ Food detail modal with nutrition breakdown
- ✅ Fast-loading, lightweight (vanilla JS)
- ✅ Accessible (WCAG-compliant)
- ✅ Clean, modern UI

## 📁 Project Structure

```
web-scrapping/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application
│   │   ├── database.py          # Database connection
│   │   ├── models/              # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   └── food.py
│   │   ├── schemas/             # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   └── food.py
│   │   ├── services/            # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── food_service.py
│   │   │   └── data_collector.py
│   │   └── api/                 # API routes
│   │       ├── __init__.py
│   │       └── food.py
│   ├── scripts/
│   │   └── collect_data.py      # Data collection script
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   ├── i18n.js              # Internationalization
│   │   ├── api.js               # API client
│   │   └── app.js                # Main app logic
│   └── README.md
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+ 
- pip (Python package manager)
- Modern web browser

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Optional: Configure API credentials:**
   ```bash
   cp .env.example .env
   # Edit .env and add your Edamam API credentials (optional)
   ```

5. **Initialize database and collect data:**
   ```bash
   python scripts/collect_data.py
   ```
   This will create the database and populate it with sample data.

6. **Start the API server:**
   ```bash
   python -m app.main
   ```
   Or using uvicorn:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

   The API will be available at:
   - API: http://localhost:8000
   - Interactive Docs: http://localhost:8000/api/docs
   - ReDoc: http://localhost:8000/api/redoc

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Serve the frontend:**

   **Option A: Python HTTP Server**
   ```bash
   python -m http.server 8080
   ```

   **Option B: Node.js http-server**
   ```bash
   npx http-server -p 8080
   ```

   **Option C: VS Code Live Server**
   - Install "Live Server" extension
   - Right-click `index.html` → "Open with Live Server"

3. **Open in browser:**
   ```
   http://localhost:8080
   ```

## 📚 API Documentation

### Endpoints

#### Get Foods (Paginated)
```
GET /api/foods/
Query Parameters:
  - category_id (optional): Filter by category ID
  - page (default: 1): Page number (1-indexed)
  - page_size (default: 20, max: 100): Items per page

Response:
{
  "items": [...],
  "total": 100,
  "page": 1,
  "page_size": 20,
  "total_pages": 5
}
```

#### Get Food by ID
```
GET /api/foods/{food_id}

Response:
{
  "id": 1,
  "name": "Grilled Chicken Breast",
  "name_hindi": "ग्रिल्ड चिकन ब्रेस्ट",
  "description": "...",
  "category": {...},
  "image_url": "...",
  "macronutrients": {
    "calories": 231,
    "protein": 43.5,
    "carbohydrates": 0,
    "fats": 5.0
  }
}
```

#### Get All Categories
```
GET /api/foods/categories/all

Response: [
  {
    "id": 1,
    "name": "Breakfast",
    "name_hindi": "नाश्ता",
    "food_count": 15
  },
  ...
]
```

#### Get Category by ID
```
GET /api/foods/categories/{category_id}
```

### Interactive API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

## 🗄️ Database Schema

### Categories Table
- `id` (Primary Key)
- `name` (English)
- `name_hindi` (Hindi)
- `created_at`

### Foods Table
- `id` (Primary Key)
- `name` (English)
- `name_hindi` (Hindi)
- `description` (English)
- `description_hindi` (Hindi)
- `category_id` (Foreign Key)
- `image_url`
- `calories`
- `protein` (grams)
- `carbohydrates` (grams)
- `fats` (grams)
- `source` (API source identifier)
- `external_id` (For deduplication)
- `created_at`
- `updated_at`

## 🌐 Internationalization

The application supports English and Hindi. Users can toggle between languages using the language button in the header. Language preference is saved in browser localStorage.

### Adding More Languages

1. Add translations to `frontend/js/i18n.js`
2. Update language toggle logic if needed

## 🎨 Frontend Features

- **Mobile-First**: Optimized for mobile devices with responsive breakpoints
- **Progressive Enhancement**: Enhanced experience on larger screens
- **Accessibility**: WCAG-compliant with keyboard navigation
- **Performance**: Lazy loading images, efficient DOM updates
- **No Dependencies**: Pure vanilla JavaScript

## 🔧 Configuration

### Backend

- **Database URL**: Set `DATABASE_URL` in `.env` (defaults to SQLite)
- **API Credentials**: Add `EDAMAM_APP_ID` and `EDAMAM_APP_KEY` in `.env` for Edamam API

### Frontend

- **API URL**: Update `API_BASE_URL` in `frontend/js/api.js` if backend runs on different host/port

## 🧪 Development

### Adding New Data Sources

1. Add method to `backend/app/services/data_collector.py`
2. Implement data fetching and mapping logic
3. Call from `backend/scripts/collect_data.py`

### Extending API

1. Add endpoints in `backend/app/api/`
2. Add schemas in `backend/app/schemas/`
3. Add business logic in `backend/app/services/`

### Customizing Frontend

- **Colors**: Edit CSS variables in `frontend/css/styles.css`
- **Layout**: Modify grid columns in media queries
- **Translations**: Add keys to `frontend/js/i18n.js`

## 📦 Production Deployment

### Backend

1. Use production WSGI server (e.g., Gunicorn with Uvicorn workers)
2. Set up proper database (PostgreSQL recommended)
3. Configure environment variables
4. Enable HTTPS
5. Set up logging and monitoring

### Frontend

1. Update `API_BASE_URL` to production API
2. Minify CSS and JavaScript
3. Optimize images
4. Enable compression
5. Set up CDN (optional)

## 🐛 Troubleshooting

### Backend Issues

- **Database errors**: Ensure SQLite file permissions are correct
- **API connection errors**: Check if Edamam credentials are valid (if using)
- **Import errors**: Verify virtual environment is activated

### Frontend Issues

- **API not loading**: Check CORS settings in backend, verify API URL
- **Images not showing**: Check image URLs, verify CORS for external images
- **Language not switching**: Clear localStorage and refresh

## 📝 License

This project is built for educational/production purposes.

## 🤝 Contributing

This is an MVP project. For production use, consider:
- Adding authentication/authorization
- Implementing search functionality
- Adding more data sources
- Enhanced error handling
- Unit and integration tests
- CI/CD pipeline

## 📞 Support

For issues or questions:
1. Check the README files in `backend/` and `frontend/` directories
2. Review API documentation at `/api/docs`
3. Check browser console and server logs for errors

---

**Built with ❤️ using FastAPI, SQLAlchemy, and Vanilla JavaScript**
