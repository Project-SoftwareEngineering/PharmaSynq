import api from './api';

export const analyticsService = {
    // Get profit analysis
    getProfitAnalysis: async (startDate, endDate) => {
        const params = new URLSearchParams();
        if (startDate) params.append('start_date', startDate);
        if (endDate) params.append('end_date', endDate);

        const response = await api.get(`/analytics/profit-analysis?${params.toString()}`);
        return response.data;
    },

    // Get sales trends
    getSalesTrends: async (period = 'daily', days = 30) => {
        const response = await api.get(`/analytics/sales-trends?period=${period}&days=${days}`);
        return response.data;
    },

    // Get inventory value analysis
    getInventoryValue: async () => {
        const response = await api.get('/analytics/inventory-value');
        return response.data;
    },

    // Get purchase analysis
    getPurchaseAnalysis: async (days = 30) => {
        const response = await api.get(`/analytics/purchase-analysis?days=${days}`);
        return response.data;
    },

    // Get performance metrics
    getPerformanceMetrics: async () => {
        const response = await api.get('/analytics/performance-metrics');
        return response.data;
    }
};
