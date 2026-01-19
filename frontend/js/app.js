/**
 * Main application logic
 */

let currentPage = 1;
let currentCategoryId = null;
let totalPages = 0;
let pageSize = 20;
let categories = [];

/**
 * Initialize application
 */
async function init() {
    try {
        // Load categories
        await loadCategories();
        
        // Load foods
        await loadFoods();
        
        // Setup language toggle
        const langToggle = document.getElementById('langToggle');
        if (langToggle) {
            langToggle.addEventListener('click', () => {
                i18n.toggleLanguage();
                // Reload current view with new language
                renderFoods();
                renderCategories();
            });
        }
    } catch (error) {
        console.error('Initialization error:', error);
        showError(i18n.t('error.loadFailed'));
    }
}

/**
 * Load categories from API
 */
async function loadCategories() {
    try {
        categories = await api.getCategories();
        renderCategories();
    } catch (error) {
        console.error('Failed to load categories:', error);
        // Continue without categories
    }
}

/**
 * Render category tabs
 */
function renderCategories() {
    const categoryTabs = document.getElementById('categoryTabs');
    if (!categoryTabs) return;
    
    // Clear existing tabs (except "All")
    const allTab = categoryTabs.querySelector('[data-category="all"]');
    categoryTabs.innerHTML = '';
    categoryTabs.appendChild(allTab);
    
    // Add category tabs
    categories.forEach(category => {
        const tab = document.createElement('button');
        tab.className = 'category-tab';
        tab.setAttribute('data-category', category.id);
        tab.setAttribute('role', 'tab');
        tab.textContent = i18n.getCategoryName(category);
        tab.onclick = () => selectCategory(category.id);
        
        categoryTabs.appendChild(tab);
    });
}

/**
 * Select category filter
 */
function selectCategory(categoryId) {
    currentCategoryId = categoryId;
    currentPage = 1;
    
    // Update active tab
    document.querySelectorAll('.category-tab').forEach(tab => {
        tab.classList.remove('active');
        if (tab.getAttribute('data-category') === (categoryId ? categoryId.toString() : 'all')) {
            tab.classList.add('active');
        }
    });
    
    loadFoods();
}

/**
 * Load foods from API
 */
async function loadFoods() {
    showLoading(true);
    hideError();
    
    try {
        const data = await api.getFoods(currentCategoryId, currentPage, pageSize);
        
        totalPages = data.total_pages;
        renderFoods(data.items);
        renderPagination(data);
        
    } catch (error) {
        console.error('Failed to load foods:', error);
        showError(i18n.t('error.loadFailed'));
    } finally {
        showLoading(false);
    }
}

/**
 * Render food cards
 */
function renderFoods(foods = []) {
    const foodGrid = document.getElementById('foodGrid');
    if (!foodGrid) return;
    
    if (foods.length === 0) {
        foodGrid.innerHTML = `
            <div style="grid-column: 1 / -1; text-align: center; padding: 2rem; color: var(--text-secondary);">
                <p>${i18n.t('common.noFoods') || 'No foods found'}</p>
            </div>
        `;
        return;
    }
    
    foodGrid.innerHTML = foods.map(food => createFoodCard(food)).join('');
    
    // Add click and keyboard handlers
    foodGrid.querySelectorAll('.food-card').forEach(card => {
        card.addEventListener('click', () => {
            const foodId = parseInt(card.getAttribute('data-food-id'));
            showFoodDetail(foodId);
        });
        
        // Keyboard accessibility
        card.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                const foodId = parseInt(card.getAttribute('data-food-id'));
                showFoodDetail(foodId);
            }
        });
    });
}

/**
 * Create food card HTML
 */
function createFoodCard(food) {
    const name = i18n.getFoodName(food);
    const description = i18n.getFoodDescription(food);
    const macros = food.macronutrients;
    
    return `
        <div class="food-card" data-food-id="${food.id}" role="article" tabindex="0">
            ${food.image_url ? `
                <img src="${food.image_url}" 
                     alt="${name}" 
                     class="food-card-image"
                     loading="lazy"
                     onerror="this.src='data:image/svg+xml,%3Csvg xmlns=\\'http://www.w3.org/2000/svg\\' width=\\'400\\' height=\\'200\\'%3E%3Crect fill=\\'%23e0e0e0\\' width=\\'400\\' height=\\'200\\'/%3E%3Ctext x=\\'50%25\\' y=\\'50%25\\' text-anchor=\\'middle\\' dy=\\'.3em\\' fill=\\'%23999\\'%3ENo Image%3C/text%3E%3C/svg%3E'">
            ` : ''}
            <div class="food-card-content">
                <h3 class="food-card-name">${escapeHtml(name)}</h3>
                <p class="food-card-description">${escapeHtml(description)}</p>
                <div class="food-card-macros">
                    <span class="macro-badge">
                        <strong>${Math.round(macros.calories)}</strong> ${i18n.t('food.calories')}
                    </span>
                    <span class="macro-badge">
                        <strong>${macros.protein.toFixed(1)}</strong>${i18n.t('food.grams')} ${i18n.t('food.protein')}
                    </span>
                </div>
            </div>
        </div>
    `;
}

/**
 * Render pagination controls
 */
function renderPagination(data) {
    const pagination = document.getElementById('pagination');
    if (!pagination) return;
    
    if (data.total_pages <= 1) {
        pagination.style.display = 'none';
        return;
    }
    
    pagination.style.display = 'flex';
    
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const pageInfo = document.getElementById('pageInfo');
    
    prevBtn.disabled = currentPage === 1;
    nextBtn.disabled = currentPage >= data.total_pages;
    
    pageInfo.textContent = `${i18n.t('pagination.page')} ${data.page} ${i18n.t('pagination.of')} ${data.total_pages}`;
}

/**
 * Change page
 */
function changePage(delta) {
    const newPage = currentPage + delta;
    if (newPage >= 1 && newPage <= totalPages) {
        currentPage = newPage;
        loadFoods();
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

/**
 * Show food detail modal
 */
async function showFoodDetail(foodId) {
    const modal = document.getElementById('foodModal');
    const modalBody = document.getElementById('modalBody');
    
    if (!modal || !modalBody) return;
    
    showLoading(true);
    modal.classList.add('active');
    modalBody.innerHTML = '';
    
    try {
        const food = await api.getFoodById(foodId);
        renderFoodDetail(food);
    } catch (error) {
        console.error('Failed to load food details:', error);
        modalBody.innerHTML = `
            <div style="text-align: center; padding: 2rem;">
                <p>${i18n.t('error.notFound')}</p>
            </div>
        `;
    } finally {
        showLoading(false);
    }
}

/**
 * Render food detail in modal
 */
function renderFoodDetail(food) {
    const name = i18n.getFoodName(food);
    const description = i18n.getFoodDescription(food);
    const categoryName = i18n.getCategoryName(food.category);
    const macros = food.macronutrients;
    
    const modalBody = document.getElementById('modalBody');
    modalBody.innerHTML = `
        ${food.image_url ? `
            <img src="${food.image_url}" 
                 alt="${name}" 
                 class="modal-image"
                 loading="lazy"
                 onerror="this.style.display='none'">
        ` : ''}
        <h2 class="modal-title">${escapeHtml(name)}</h2>
        <span class="modal-category">${escapeHtml(categoryName)}</span>
        
        ${description ? `
            <div class="modal-section">
                <h3 class="modal-section-title">${i18n.t('food.description')}</h3>
                <p class="modal-description">${escapeHtml(description)}</p>
            </div>
        ` : ''}
        
        <div class="modal-section">
            <h3 class="modal-section-title">${i18n.t('food.macronutrients')}</h3>
            <div class="macros-grid">
                <div class="macro-item">
                    <span class="macro-value">${Math.round(macros.calories)}</span>
                    <span class="macro-label">${i18n.t('food.calories')}</span>
                </div>
                <div class="macro-item">
                    <span class="macro-value">${macros.protein.toFixed(1)}${i18n.t('food.grams')}</span>
                    <span class="macro-label">${i18n.t('food.protein')}</span>
                </div>
                <div class="macro-item">
                    <span class="macro-value">${macros.carbohydrates.toFixed(1)}${i18n.t('food.grams')}</span>
                    <span class="macro-label">${i18n.t('food.carbohydrates')}</span>
                </div>
                <div class="macro-item">
                    <span class="macro-value">${macros.fats.toFixed(1)}${i18n.t('food.grams')}</span>
                    <span class="macro-label">${i18n.t('food.fats')}</span>
                </div>
            </div>
        </div>
    `;
}

/**
 * Close modal
 */
function closeModal() {
    const modal = document.getElementById('foodModal');
    if (modal) {
        modal.classList.remove('active');
    }
}

/**
 * Show loading indicator
 */
function showLoading(show) {
    const loading = document.getElementById('loading');
    if (loading) {
        loading.style.display = show ? 'block' : 'none';
    }
}

/**
 * Show error message
 */
function showError(message) {
    const error = document.getElementById('error');
    const errorMessage = document.getElementById('errorMessage');
    if (error && errorMessage) {
        errorMessage.textContent = message;
        error.style.display = 'block';
    }
}

/**
 * Hide error message
 */
function hideError() {
    const error = document.getElementById('error');
    if (error) {
        error.style.display = 'none';
    }
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Close modal on Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeModal();
    }
});

// Initialize app when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
