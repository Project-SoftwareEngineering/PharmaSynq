import api from './api';

export const authService = {
    login: async (email, password) => {
        try {
            console.log('Attempting login with:', { username: email, password: '***' });
            // Backend expects username, not email - treat email input as username
            const response = await api.post('/auth/login', { username: email, password });
            console.log('Login response:', response.data);

            // Simple auth doesn't use JWT tokens, just store user info
            if (response.data.success) {
                localStorage.setItem('user', JSON.stringify(response.data.user));
                localStorage.setItem('authenticated', 'true');
            }
            return response.data;
        } catch (error) {
            console.error('Login error:', error);
            throw error;
        }
    },

    register: async (userData) => {
        const response = await api.post('/auth/register', userData);
        return response.data;
    },

    logout: () => {
        localStorage.removeItem('user');
        localStorage.removeItem('authenticated');
    },

    getCurrentUser: async () => {
        // For simple auth, return stored user info
        const user = localStorage.getItem('user');
        return user ? JSON.parse(user) : null;
    },

    isAuthenticated: () => {
        return localStorage.getItem('authenticated') === 'true';
    }
};

export const medicineService = {
    getAll: async (params = {}) => {
        const response = await api.get('/medicines', { params });
        return response.data;
    },

    search: async (params = {}) => {
        const response = await api.get('/medicines/search', { params });
        return response.data;
    },

    getById: async (id) => {
        const response = await api.get(`/medicines/${id}`);
        return response.data;
    },

    create: async (medicineData) => {
        const response = await api.post('/medicines', medicineData);
        return response.data;
    },

    update: async (id, medicineData) => {
        const response = await api.put(`/medicines/${id}`, medicineData);
        return response.data;
    },

    delete: async (id) => {
        const response = await api.delete(`/medicines/${id}`);
        return response.data;
    },

    getExpiringSoon: async (days = 30) => {
        const response = await api.get(`/medicines/expiring/soon?days=${days}`);
        return response.data;
    },

    getLowStock: async (threshold = 10) => {
        const response = await api.get(`/medicines/stock/low?threshold=${threshold}`);
        return response.data;
    },

    getCategories: async () => {
        const response = await api.get('/medicines/categories/list');
        return response.data;
    },

    getManufacturers: async () => {
        const response = await api.get('/medicines/manufacturers/list');
        return response.data;
    }
};

export const salesService = {
    create: async (saleData) => {
        const response = await api.post('/sales', saleData);
        return response.data;
    },

    getAll: async (params = {}) => {
        const response = await api.get('/sales', { params });
        return response.data;
    },

    getById: async (id) => {
        const response = await api.get(`/sales/${id}`);
        return response.data;
    },

    uploadPrescription: async (saleId, file) => {
        const formData = new FormData();
        formData.append('file', file);
        const response = await api.post(`/sales/${saleId}/prescription`, formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });
        return response.data;
    },

    getTodayStats: async () => {
        const response = await api.get('/sales/today/stats');
        return response.data;
    }
};

export const wholesalerBillService = {
    uploadForOCR: async (file) => {
        const formData = new FormData();
        formData.append('file', file);
        const response = await api.post('/wholesaler-bills/upload-ocr', formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });
        return response.data;
    },

    confirmOCRData: async (extractedData, force = false) => {
        const response = await api.post(`/wholesaler-bills/confirm-ocr?force=${force}`, extractedData);
        return response.data;
    },

    checkDuplicate: async (billNo) => {
        const response = await api.get(`/wholesaler-bills/check-duplicate/${billNo}`);
        return response.data;
    },

    getAll: async (params = {}) => {
        const response = await api.get('/wholesaler-bills', { params });
        return response.data;
    },

    getById: async (id) => {
        const response = await api.get(`/wholesaler-bills/${id}`);
        return response.data;
    },

    delete: async (id) => {
        const response = await api.delete(`/wholesaler-bills/${id}`);
        return response.data;
    }
};

export const notificationService = {
    getAll: async (unreadOnly = false, limit = 50) => {
        const response = await api.get(`/notifications?unread_only=${unreadOnly}&limit=${limit}`);
        return response.data;
    },

    markAsRead: async (id) => {
        const response = await api.put(`/notifications/${id}/read`);
        return response.data;
    },

    markAllAsRead: async () => {
        const response = await api.put('/notifications/read-all');
        return response.data;
    },

    checkExpiries: async (daysAhead = 30) => {
        const response = await api.post(`/notifications/check-expiries?days_ahead=${daysAhead}`);
        return response.data;
    },

    checkLowStock: async (threshold = 10) => {
        const response = await api.post(`/notifications/check-low-stock?threshold=${threshold}`);
        return response.data;
    },

    runAllChecks: async () => {
        const response = await api.post('/notifications/run-all-checks');
        return response.data;
    },

    getStats: async () => {
        const response = await api.get('/notifications/stats');
        return response.data;
    }
};

export const dashboardService = {
    getStats: async () => {
        const response = await api.get('/dashboard/stats');
        return response.data;
    },

    getRecentSales: async (limit = 10) => {
        const response = await api.get(`/dashboard/recent-sales?limit=${limit}`);
        return response.data;
    },

    getTopSellingMedicines: async (limit = 10, days = 30) => {
        const response = await api.get(`/dashboard/top-selling-medicines?limit=${limit}&days=${days}`);
        return response.data;
    },

    getMonthlyRevenue: async (months = 12) => {
        const response = await api.get(`/dashboard/monthly-revenue?months=${months}`);
        return response.data;
    }
};

export const analyticsService = {
    getProfitAnalysis: async (startDate, endDate) => {
        const params = new URLSearchParams();
        if (startDate) params.append('start_date', startDate);
        if (endDate) params.append('end_date', endDate);

        const response = await api.get(`/analytics/profit-analysis?${params.toString()}`);
        return response.data;
    },

    getSalesTrends: async (period = 'daily', days = 30) => {
        const response = await api.get(`/analytics/sales-trends?period=${period}&days=${days}`);
        return response.data;
    },

    getInventoryValue: async () => {
        const response = await api.get('/analytics/inventory-value');
        return response.data;
    },

    getPurchaseAnalysis: async (days = 30) => {
        const response = await api.get(`/analytics/purchase-analysis?days=${days}`);
        return response.data;
    },

    getPerformanceMetrics: async () => {
        const response = await api.get('/analytics/performance-metrics');
        return response.data;
    }
};