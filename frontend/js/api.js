/**
 * API client for food data
 */

const API_BASE_URL = 'http://localhost:8000/api';

const api = {
    /**
     * Make HTTP request with error handling
     */
    async request(endpoint, options = {}) {
        const url = `${API_BASE_URL}${endpoint}`;
        
        try {
            const response = await fetch(url, {
                ...options,
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers,
                },
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('API request failed:', error);
            throw error;
        }
    },
    
    /**
     * Get paginated list of foods
     */
    async getFoods(categoryId = null, page = 1, pageSize = 20) {
        const params = new URLSearchParams({
            page: page.toString(),
            page_size: pageSize.toString(),
        });
        
        if (categoryId) {
            params.append('category_id', categoryId.toString());
        }
        
        return this.request(`/foods/?${params.toString()}`);
    },
    
    /**
     * Get food by ID
     */
    async getFoodById(foodId) {
        return this.request(`/foods/${foodId}`);
    },
    
    /**
     * Get all categories
     */
    async getCategories() {
        return this.request('/foods/categories/all');
    },
    
    /**
     * Get category by ID
     */
    async getCategoryById(categoryId) {
        return this.request(`/foods/categories/${categoryId}`);
    },
};

// Export for use in other scripts
window.api = api;
