# Food Data Aggregation - Frontend

Mobile-first, responsive frontend for the food data aggregation application with multi-language support (English + Hindi).

## Features

- 📱 **Mobile-First Design**: Optimized for mobile devices with responsive breakpoints
- 🌐 **Multi-Language Support**: English and Hindi with easy language toggle
- 🎨 **Modern UI**: Clean, accessible, and fast-loading interface
- 📄 **Pagination**: Server-side pagination for efficient data loading
- 🏷️ **Category Filtering**: Filter foods by category
- 🔍 **Food Details**: Modal view with complete nutrition information
- ♿ **Accessible**: WCAG-compliant with keyboard navigation support

## Setup

### 1. Prerequisites

- Backend API running on `http://localhost:8000` (or update `API_BASE_URL` in `js/api.js`)

### 2. Serve the Frontend

#### Option A: Using Python HTTP Server

```bash
cd frontend
python -m http.server 8080
```

#### Option B: Using Node.js http-server

```bash
cd frontend
npx http-server -p 8080
```

#### Option C: Using VS Code Live Server

1. Install "Live Server" extension in VS Code
2. Right-click on `index.html` and select "Open with Live Server"

### 3. Access the Application

Open your browser and navigate to:
- `http://localhost:8080`

## Project Structure

```
frontend/
├── index.html          # Main HTML file
├── css/
│   └── styles.css      # All styles (mobile-first)
├── js/
│   ├── i18n.js         # Internationalization logic
│   ├── api.js          # API client
│   └── app.js          # Main application logic
└── README.md
```

## Configuration

### Change API URL

Edit `js/api.js` and update the `API_BASE_URL` constant:

```javascript
const API_BASE_URL = 'http://your-api-url:8000/api';
```

### Add More Languages

1. Add translations to `js/i18n.js` in the `translations` object
2. Update language toggle logic if needed

## Features Explained

### Mobile-First Design

- Starts with mobile layout (single column)
- Progressive enhancement for larger screens
- Touch-friendly buttons and interactions
- Optimized images with lazy loading

### Internationalization (i18n)

- Language preference saved in localStorage
- Automatic translation of all UI elements
- Food names and descriptions in selected language
- Fallback to English if translation missing

### Performance

- Lazy loading images
- Efficient DOM updates
- Minimal JavaScript bundle
- No external dependencies (vanilla JS)

### Accessibility

- Semantic HTML
- ARIA labels and roles
- Keyboard navigation support
- Focus indicators
- Screen reader friendly

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Customization

### Colors

Edit CSS variables in `css/styles.css`:

```css
:root {
    --primary-color: #2c3e50;
    --secondary-color: #3498db;
    /* ... */
}
```

### Layout

Modify grid columns in `css/styles.css`:

```css
@media (min-width: 1024px) {
    .food-grid {
        grid-template-columns: repeat(3, 1fr); /* Change number of columns */
    }
}
```

## Development

### Adding New Features

1. **New API Endpoint**: Add method to `js/api.js`
2. **New UI Component**: Add HTML structure and styles
3. **New Translation**: Add keys to `js/i18n.js`

### Testing

- Test on multiple screen sizes
- Test language switching
- Test keyboard navigation
- Test with slow network (throttle in DevTools)

## Production Deployment

1. Update `API_BASE_URL` to production API URL
2. Minify CSS and JavaScript (optional)
3. Optimize images
4. Enable compression on server
5. Set up HTTPS

## Troubleshooting

### API Connection Issues

- Check if backend is running
- Verify CORS settings in backend
- Check browser console for errors

### Images Not Loading

- Check image URLs in API response
- Verify CORS for image sources
- Check network tab in DevTools

### Language Not Switching

- Clear localStorage: `localStorage.clear()`
- Check browser console for errors
- Verify translations exist in `i18n.js`
