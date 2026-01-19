/**
 * Internationalization (i18n) support for English and Hindi
 */

const i18n = {
    currentLang: 'en',
    
    translations: {
        en: {
            // App
            'app.title': 'Food Data',
            'app.footer': 'Food Data Aggregation Application',
            
            // Common
            'common.loading': 'Loading...',
            'common.retry': 'Retry',
            'common.close': 'Close',
            'common.error': 'Error',
            'common.noFoods': 'No foods found',
            
            // Categories
            'category.all': 'All',
            'category.breakfast': 'Breakfast',
            'category.mainCourse': 'Main Course',
            'category.snacks': 'Snacks',
            'category.desserts': 'Desserts',
            'category.beverages': 'Beverages',
            
            // Food
            'food.description': 'Description',
            'food.macronutrients': 'Macronutrients',
            'food.calories': 'Calories',
            'food.protein': 'Protein',
            'food.carbohydrates': 'Carbohydrates',
            'food.fats': 'Fats',
            'food.grams': 'g',
            'food.noDescription': 'No description available',
            
            // Pagination
            'pagination.previous': 'Previous',
            'pagination.next': 'Next',
            'pagination.page': 'Page',
            'pagination.of': 'of',
            
            // Errors
            'error.loadFailed': 'Failed to load foods. Please try again.',
            'error.network': 'Network error. Please check your connection.',
            'error.notFound': 'Food not found.',
        },
        
        hi: {
            // App
            'app.title': 'खाद्य डेटा',
            'app.footer': 'खाद्य डेटा एकत्रीकरण एप्लिकेशन',
            
            // Common
            'common.loading': 'लोड हो रहा है...',
            'common.retry': 'पुनः प्रयास करें',
            'common.close': 'बंद करें',
            'common.error': 'त्रुटि',
            'common.noFoods': 'कोई खाद्य पदार्थ नहीं मिला',
            
            // Categories
            'category.all': 'सभी',
            'category.breakfast': 'नाश्ता',
            'category.mainCourse': 'मुख्य व्यंजन',
            'category.snacks': 'स्नैक्स',
            'category.desserts': 'मिठाई',
            'category.beverages': 'पेय',
            
            // Food
            'food.description': 'विवरण',
            'food.macronutrients': 'मैक्रोन्यूट्रिएंट्स',
            'food.calories': 'कैलोरी',
            'food.protein': 'प्रोटीन',
            'food.carbohydrates': 'कार्बोहाइड्रेट',
            'food.fats': 'वसा',
            'food.grams': 'ग्राम',
            'food.noDescription': 'कोई विवरण उपलब्ध नहीं',
            
            // Pagination
            'pagination.previous': 'पिछला',
            'pagination.next': 'अगला',
            'pagination.page': 'पृष्ठ',
            'pagination.of': 'का',
            
            // Errors
            'error.loadFailed': 'खाद्य पदार्थ लोड करने में विफल। कृपया पुनः प्रयास करें।',
            'error.network': 'नेटवर्क त्रुटि। कृपया अपना कनेक्शन जांचें।',
            'error.notFound': 'खाद्य पदार्थ नहीं मिला।',
        }
    },
    
    /**
     * Initialize i18n - load saved language preference
     */
    init() {
        const savedLang = localStorage.getItem('preferredLanguage') || 'en';
        this.setLanguage(savedLang);
    },
    
    /**
     * Set current language
     */
    setLanguage(lang) {
        if (!this.translations[lang]) {
            console.warn(`Language ${lang} not supported, falling back to English`);
            lang = 'en';
        }
        
        this.currentLang = lang;
        localStorage.setItem('preferredLanguage', lang);
        this.translatePage();
    },
    
    /**
     * Get translation for a key
     */
    t(key) {
        return this.translations[this.currentLang][key] || 
               this.translations['en'][key] || 
               key;
    },
    
    /**
     * Translate all elements with data-i18n attribute
     */
    translatePage() {
        const elements = document.querySelectorAll('[data-i18n]');
        elements.forEach(element => {
            const key = element.getAttribute('data-i18n');
            const translation = this.t(key);
            
            if (element.tagName === 'INPUT' || element.tagName === 'TEXTAREA') {
                element.placeholder = translation;
            } else if (element.hasAttribute('aria-label')) {
                element.setAttribute('aria-label', translation);
            } else {
                element.textContent = translation;
            }
        });
        
        // Update language toggle button text
        const langToggle = document.getElementById('langText');
        if (langToggle) {
            langToggle.textContent = this.currentLang === 'en' ? 'हिंदी' : 'English';
        }
    },
    
    /**
     * Toggle between English and Hindi
     */
    toggleLanguage() {
        const newLang = this.currentLang === 'en' ? 'hi' : 'en';
        this.setLanguage(newLang);
    },
    
    /**
     * Get localized food name
     */
    getFoodName(food) {
        if (this.currentLang === 'hi' && food.name_hindi) {
            return food.name_hindi;
        }
        return food.name;
    },
    
    /**
     * Get localized food description
     */
    getFoodDescription(food) {
        if (this.currentLang === 'hi' && food.description_hindi) {
            return food.description_hindi;
        }
        return food.description || this.t('food.noDescription');
    },
    
    /**
     * Get localized category name
     */
    getCategoryName(category) {
        if (this.currentLang === 'hi' && category.name_hindi) {
            return category.name_hindi;
        }
        return category.name;
    }
};

// Initialize i18n when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => i18n.init());
} else {
    i18n.init();
}

// Export for use in other scripts
window.i18n = i18n;
