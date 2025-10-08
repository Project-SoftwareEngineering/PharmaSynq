import { create } from 'zustand';
import { authService } from '../services';

const useAuthStore = create((set, get) => ({
    user: null,
    isAuthenticated: false,
    isLoading: false,

    login: async (email, password) => {
        set({ isLoading: true });
        try {
            const response = await authService.login(email, password);
            if (response.success) {
                const user = await authService.getCurrentUser();
                set({ user, isAuthenticated: true, isLoading: false });
                return { success: true };
            } else {
                set({ isLoading: false });
                return { success: false, error: response.message || 'Login failed' };
            }
        } catch (error) {
            set({ isLoading: false });
            return {
                success: false,
                error: error.response?.data?.detail || error.message || 'Login failed'
            };
        }
    },

    register: async (userData) => {
        set({ isLoading: true });
        try {
            await authService.register(userData);
            set({ isLoading: false });
            return { success: true };
        } catch (error) {
            set({ isLoading: false });
            return {
                success: false,
                error: error.response?.data?.detail || 'Registration failed'
            };
        }
    },

    logout: () => {
        authService.logout();
        set({ user: null, isAuthenticated: false });
    },

    initializeAuth: async () => {
        if (authService.isAuthenticated()) {
            try {
                const user = await authService.getCurrentUser();
                set({ user, isAuthenticated: true });
            } catch (error) {
                authService.logout();
                set({ user: null, isAuthenticated: false });
            }
        }
    }
}));

export default useAuthStore;