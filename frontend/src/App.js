import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import useAuthStore from './store/authStore';
import Layout from './components/Layout';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Inventory from './pages/Inventory';
import Sales from './pages/Sales';
import AddWholesalerBill from './pages/AddWholesalerBill';
import SalesHistory from './pages/SalesHistory';
import Notifications from './pages/Notifications';
import Analytics from './pages/Analytics';
import ProtectedRoute from './components/ProtectedRoute';

function App() {
    const { isAuthenticated, initializeAuth } = useAuthStore();

    React.useEffect(() => {
        initializeAuth();
    }, [initializeAuth]);

    return (
        <div className="App">
            <Router>
                <Routes>
                    <Route
                        path="/login"
                        element={!isAuthenticated ? <Login /> : <Navigate to="/" />}
                    />
                    <Route path="/" element={
                        <ProtectedRoute>
                            <Layout />
                        </ProtectedRoute>
                    }>
                        <Route index element={<Dashboard />} />
                        <Route path="inventory" element={<Inventory />} />
                        <Route path="sales" element={<Sales />} />
                        <Route path="add-bill" element={<AddWholesalerBill />} />
                        <Route path="sales-history" element={<SalesHistory />} />
                        <Route path="notifications" element={<Notifications />} />
                        <Route path="analytics" element={<Analytics />} />
                    </Route>
                </Routes>
            </Router>
            <Toaster
                position="top-right"
                toastOptions={{
                    duration: 3000,
                    style: {
                        background: '#363636',
                        color: '#fff',
                    },
                }}
            />
        </div>
    );
}

export default App;