import React, { useState, useEffect } from 'react';
import {
    ChartBarIcon,
    CurrencyDollarIcon,
    ExclamationTriangleIcon,
    ClockIcon,
    ShoppingBagIcon,
    ArchiveBoxIcon
} from '@heroicons/react/24/outline';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar } from 'recharts';
import { dashboardService } from '../services';
import { toast } from 'react-hot-toast';

const StatCard = ({ title, value, icon: Icon, color, change }) => (
    <div className={`stat-card border-${color}-500`}>
        <div className="flex items-center">
            <div className="flex-shrink-0">
                <Icon className={`h-8 w-8 text-${color}-600`} />
            </div>
            <div className="ml-5 w-0 flex-1">
                <dl>
                    <dt className="text-sm font-medium text-gray-500 truncate">{title}</dt>
                    <dd className="text-lg font-medium text-gray-900">{value}</dd>
                    {change && (
                        <dd className={`text-sm ${change.positive ? 'text-green-600' : 'text-red-600'}`}>
                            {change.positive ? '+' : ''}{change.value}% from yesterday
                        </dd>
                    )}
                </dl>
            </div>
        </div>
    </div>
);

const Dashboard = () => {
    const [stats, setStats] = useState(null);
    const [recentSales, setRecentSales] = useState([]);
    const [topMedicines, setTopMedicines] = useState([]);
    const [monthlyRevenue, setMonthlyRevenue] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchDashboardData = async () => {
            try {
                setLoading(true);

                const [statsData, salesData, medicinesData, revenueData] = await Promise.all([
                    dashboardService.getStats(),
                    dashboardService.getRecentSales(5),
                    dashboardService.getTopSellingMedicines(5, 30),
                    dashboardService.getMonthlyRevenue(6)
                ]);

                setStats(statsData);
                setRecentSales(salesData);
                setTopMedicines(medicinesData);
                setMonthlyRevenue(revenueData);
            } catch (error) {
                toast.error('Failed to load dashboard data');
                console.error('Dashboard data fetch error:', error);
            } finally {
                setLoading(false);
            }
        };

        fetchDashboardData();
    }, []);

    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
            </div>
        );
    }

    return (
        <div className="space-y-6">
            {/* Page Header */}
            <div>
                <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
                <p className="mt-1 text-sm text-gray-500">
                    Welcome back! Here's what's happening at your pharmacy today.
                </p>
            </div>

            {/* Stats Grid */}
            <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-3">
                <StatCard
                    title="Total Medicines"
                    value={stats?.total_medicines || 0}
                    icon={ArchiveBoxIcon}
                    color="blue"
                />
                <StatCard
                    title="Today's Sales"
                    value={stats?.total_sales_today || 0}
                    icon={ShoppingBagIcon}
                    color="green"
                />
                <StatCard
                    title="Today's Revenue"
                    value={`₹${stats?.revenue_today?.toFixed(2) || '0.00'}`}
                    icon={CurrencyDollarIcon}
                    color="green"
                />
                <StatCard
                    title="Low Stock Items"
                    value={stats?.low_stock_count || 0}
                    icon={ExclamationTriangleIcon}
                    color="yellow"
                />
                <StatCard
                    title="Expiring Soon"
                    value={stats?.expiring_soon_count || 0}
                    icon={ClockIcon}
                    color="orange"
                />
                <StatCard
                    title="Expired Items"
                    value={stats?.expired_count || 0}
                    icon={ExclamationTriangleIcon}
                    color="red"
                />
            </div>

            {/* Charts Section */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {/* Monthly Revenue Chart */}
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-4">Monthly Revenue</h3>
                    <div className="h-64">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={monthlyRevenue}>
                                <CartesianGrid strokeDasharray="3 3" />
                                <XAxis dataKey="month_name" tick={{ fontSize: 12 }} />
                                <YAxis tick={{ fontSize: 12 }} />
                                <Tooltip
                                    formatter={(value) => [`₹${value.toFixed(2)}`, 'Revenue']}
                                    labelStyle={{ color: '#374151' }}
                                />
                                <Line
                                    type="monotone"
                                    dataKey="total_revenue"
                                    stroke="#2563eb"
                                    strokeWidth={2}
                                    dot={{ fill: '#2563eb', strokeWidth: 2, r: 4 }}
                                />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Top Selling Medicines */}
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-4">Top Selling Medicines (Last 30 Days)</h3>
                    <div className="h-64">
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={topMedicines} layout="horizontal">
                                <CartesianGrid strokeDasharray="3 3" />
                                <XAxis type="number" tick={{ fontSize: 12 }} />
                                <YAxis dataKey="medicine_name" type="category" width={100} tick={{ fontSize: 10 }} />
                                <Tooltip
                                    formatter={(value) => [value, 'Units Sold']}
                                    labelStyle={{ color: '#374151' }}
                                />
                                <Bar dataKey="total_sold" fill="#10b981" />
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>

            {/* Recent Sales */}
            <div className="card">
                <div className="flex items-center justify-between mb-4">
                    <h3 className="text-lg font-medium text-gray-900">Recent Sales</h3>
                    <ChartBarIcon className="h-5 w-5 text-gray-400" />
                </div>
                <div className="overflow-x-auto">
                    <table className="min-w-full divide-y divide-gray-200">
                        <thead className="bg-gray-50">
                            <tr>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Invoice No
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Customer
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Amount
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Date
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Sold By
                                </th>
                            </tr>
                        </thead>
                        <tbody className="bg-white divide-y divide-gray-200">
                            {recentSales.map((sale) => (
                                <tr key={sale.id}>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                                        {sale.invoice_no}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {sale.customer_name || 'Walk-in Customer'}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                        ₹{sale.total_amount.toFixed(2)}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {new Date(sale.sold_at).toLocaleDateString()}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {sale.sold_by}
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                    {recentSales.length === 0 && (
                        <div className="text-center py-8 text-gray-500">
                            No recent sales found
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Dashboard;