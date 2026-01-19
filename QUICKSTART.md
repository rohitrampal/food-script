# Quick Start Guide

Get the Food Data Aggregation application up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Step 1: Setup Backend (2 minutes)

```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database with sample data
python scripts/collect_data.py

# Start the API server
python run.py
```

The backend will be running at: **http://localhost:8000**

✅ Verify it's working: Open http://localhost:8000/api/docs in your browser

## Step 2: Setup Frontend (1 minute)

Open a **new terminal window** and run:

```bash
# Navigate to frontend directory
cd frontend

# Start a simple HTTP server
python -m http.server 8080
```

The frontend will be available at: **http://localhost:8080**

## Step 3: Use the Application

1. Open your browser and go to: **http://localhost:8080**
2. Browse foods by category
3. Click on any food card to see detailed nutrition information
4. Toggle between English and Hindi using the language button

## Troubleshooting

### Backend won't start
- Make sure port 8000 is not in use
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version: `python --version` (should be 3.8+)

### Frontend can't connect to API
- Ensure backend is running on http://localhost:8000
- Check browser console for CORS errors
- Verify API URL in `frontend/js/api.js`

### No foods showing
- Run the data collection script: `python backend/scripts/collect_data.py`
- Check database file exists: `backend/food_data.db`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the API at http://localhost:8000/api/docs
- Customize the frontend in `frontend/css/styles.css`
- Add more data sources in `backend/app/services/data_collector.py`

## Using Setup Scripts (Alternative)

### Windows
```bash
setup.bat
```

### macOS/Linux
```bash
chmod +x setup.sh
./setup.sh
```

---

**Happy coding! 🚀**
