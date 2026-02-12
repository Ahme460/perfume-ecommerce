/* ============================================
   AraLuxe Cart — localStorage Cart Manager
   ============================================ */

const AraLuxeCart = {
    STORAGE_KEY: 'araluxe_cart',

    /**
     * Get all cart items from localStorage
     * Each item: { product_id, name, slug, price, image, category, size, quantity }
     */
    getItems() {
        try {
            const data = localStorage.getItem(this.STORAGE_KEY);
            return data ? JSON.parse(data) : [];
        } catch (e) {
            return [];
        }
    },

    /**
     * Save items array to localStorage
     */
    _save(items) {
        localStorage.setItem(this.STORAGE_KEY, JSON.stringify(items));
        this._updateBadge();
    },

    /**
     * Add an item to the cart
     * If same product_id + size exists, increment quantity
     */
    addItem(item) {
        const items = this.getItems();
        const existingIndex = items.findIndex(
            i => i.product_id === item.product_id && i.size === item.size
        );

        if (existingIndex > -1) {
            items[existingIndex].quantity = Math.min(
                items[existingIndex].quantity + (item.quantity || 1),
                10
            );
        } else {
            items.push({
                product_id: item.product_id,
                name: item.name,
                slug: item.slug,
                price: item.price,
                image: item.image,
                category: item.category || '',
                size: item.size || '100ml',
                quantity: item.quantity || 1,
            });
        }

        this._save(items);
    },

    /**
     * Remove an item by index
     */
    removeItem(index) {
        const items = this.getItems();
        if (index >= 0 && index < items.length) {
            items.splice(index, 1);
            this._save(items);
        }
    },

    /**
     * Update quantity of item at index
     */
    updateQuantity(index, newQty) {
        const items = this.getItems();
        if (index >= 0 && index < items.length) {
            items[index].quantity = Math.max(1, Math.min(newQty, 10));
            this._save(items);
        }
    },

    /**
     * Update size of item at index
     */
    updateSize(index, newSize) {
        const items = this.getItems();
        if (index >= 0 && index < items.length) {
            // Check if same product with new size already exists
            const duplicate = items.findIndex(
                (item, i) => i !== index && item.product_id === items[index].product_id && item.size === newSize
            );
            if (duplicate > -1) {
                // Merge quantities
                items[duplicate].quantity = Math.min(items[duplicate].quantity + items[index].quantity, 10);
                items.splice(index, 1);
            } else {
                items[index].size = newSize;
            }
            this._save(items);
        }
    },

    /**
     * Clear entire cart
     */
    clear() {
        localStorage.removeItem(this.STORAGE_KEY);
        this._updateBadge();
    },

    /**
     * Get total number of items (sum of quantities)
     */
    getTotalCount() {
        return this.getItems().reduce((sum, item) => sum + item.quantity, 0);
    },

    /**
     * Get total price
     */
    getTotalPrice() {
        return this.getItems().reduce((sum, item) => sum + parseFloat(item.price) * item.quantity, 0);
    },

    /**
     * Update the cart badge in the navbar
     */
    _updateBadge() {
        const badge = document.getElementById('cartBadge');
        if (badge) {
            const count = this.getTotalCount();
            badge.textContent = count;
            badge.style.display = count > 0 ? 'flex' : 'none';
        }
    },
};

// Initialize badge on page load
document.addEventListener('DOMContentLoaded', function () {
    AraLuxeCart._updateBadge();
});
