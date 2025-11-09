import React, { useState, useEffect } from 'react';
import {
    ChartBarIcon,
    CurrencyDollarIcon,
    ExclamationTriangleIcon,
    ClockIcon,
    ShoppingBagIcon,
    ArchiveBoxIcon,
    ArrowUpIcon,
    ArrowDownIcon,
    ArrowTrendingUpIcon,
    ChartPieIcon
} from '@heroicons/react/24/outline';
import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
    BarChart,
    Bar,
    PieChart,
    Pie,
    Cell,
    Legend,
    Area,
    AreaChart
} from 'recharts';
import { dashboardService } from '../services';
import { toast } from 'react-hot-toast';

const StatCard = ({ title, value, icon: Icon, color, change, subtitle }) => {
    // Map colors to actual Tailwind classes (dynamic classes don't work with Tailwind)
    const colorClasses = {
        blue: {
            border: 'border-blue-500',
            icon: 'text-blue-600',
            bg: 'bg-blue-50'
        },
        green: {
            border: 'border-green-500',
            icon: 'text-green-600',
            bg: 'bg-green-50'
        },
        yellow: {
            border: 'border-yellow-500',
            icon: 'text-yellow-600',
            bg: 'bg-yellow-50'
        },
        orange: {
            border: 'border-orange-500',
            icon: 'text-orange-600',
            bg: 'bg-orange-50'
        },
        red: {
            border: 'border-red-500',
            icon: 'text-red-600',
            bg: 'bg-red-50'
        },
        purple: {
            border: 'border-purple-500',
            icon: 'text-purple-600',
            bg: 'bg-purple-50'
        }
    };

    const classes = colorClasses[color] || colorClasses.blue;

    return (
        <div className={`stat-card ${classes.border} hover:shadow-lg transition-shadow duration-200`}>
            <div className="flex items-center justify-between">
                <div className="flex-1">
                    <dt className="text-sm font-medium text-gray-500 truncate">{title}</dt>
                    <dd className="mt-1 text-2xl font-bold text-gray-900">{value}</dd>
                    {subtitle && (
                        <dd className="mt-1 text-xs text-gray-500">{subtitle}</dd>
                    )}
                    {change && (
                        <dd className={`mt-2 flex items-center text-sm font-medium ${change.positive ? 'text-green-600' : 'text-red-600'}`}>
                            {change.positive ? (
                                <ArrowUpIcon className="h-4 w-4 mr-1" />
                            ) : (
                                <ArrowDownIcon className="h-4 w-4 mr-1" />
                            )}
                            <span>{Math.abs(change.value)}% from yesterday</span>
                        </dd>
                    )}
                </div>
                <div className={`flex-shrink-0 ${classes.bg} p-3 rounded-lg`}>
                    <Icon className={`h-8 w-8 ${classes.icon}`} />
                </div>
            </div>
        </div>
    );
};

const Dashboard = () => {
    const [stats, setStats] = useState(null);
    const [recentSales, setRecentSales] = useState([]);
    const [topMedicines, setTopMedicines] = useState([]);
    const [monthlyRevenue, setMonthlyRevenue] = useState([]);
    const [loading, setLoading] = useState(true);
    const [timeRange, setTimeRange] = useState('6'); // months

    // Colors for charts
    const COLORS = ['#10b981', '#3b82f6', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899'];

    useEffect(() => {
        const fetchDashboardData = async () => {
            try {
                setLoading(true);

                const [statsData, salesData, medicinesData, revenueData] = await Promise.all([
                    dashboardService.getStats(),
                    dashboardService.getRecentSales(10),
                    dashboardService.getTopSellingMedicines(8, 30),
                    dashboardService.getMonthlyRevenue(parseInt(timeRange))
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
    }, [timeRange]);

    if (loading) {
        return (
            <div className="flex flex-col items-center justify-center h-96">
                <div className="animate-spin rounded-full h-16 w-16 border-b-4 border-primary-600 mb-4"></div>
                <p className="text-gray-600 font-medium">Loading dashboard data...</p>
            </div>
        );
    }

    // Prepare data for inventory health pie chart
    const inventoryHealthData = [
        { name: 'In Stock', value: (stats?.total_medicines || 0) - (stats?.low_stock_count || 0) - (stats?.expired_count || 0), color: '#10b981' },
        { name: 'Low Stock', value: stats?.low_stock_count || 0, color: '#f59e0b' },
        { name: 'Expired', value: stats?.expired_count || 0, color: '#ef4444' }
    ].filter(item => item.value > 0);

    return (
        <div className="space-y-6">
            {/* Page Header with Time Range Selector */}
            <div className="flex justify-between items-start">
                <div>
                    <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
                    <p className="mt-2 text-sm text-gray-600">
                        Welcome back! Here's what's happening at your pharmacy today.
                    </p>
                </div>
                <div className="flex items-center space-x-2">
                    <label className="text-sm font-medium text-gray-700">Time Range:</label>
                    <select
                        value={timeRange}
                        onChange={(e) => setTimeRange(e.target.value)}
                        className="input-field w-32"
                    >
                        <option value="3">3 Months</option>
                        <option value="6">6 Months</option>
                        <option value="12">12 Months</option>
                    </select>
                </div>
            </div>

            {/* Stats Grid - Enhanced */}
            <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
                <StatCard
                    title="Total Revenue Today"
                    value={`₹${stats?.revenue_today?.toFixed(2) || '0.00'}`}
                    subtitle="Across all sales"
                    icon={CurrencyDollarIcon}
                    color="green"
                />
                <StatCard
                    title="Today's Sales"
                    value={stats?.total_sales_today || 0}
                    subtitle={`Avg: ₹${stats?.total_sales_today > 0 ? (stats?.revenue_today / stats?.total_sales_today).toFixed(2) : '0.00'}`}
                    icon={ShoppingBagIcon}
                    color="blue"
                />
                <StatCard
                    title="Total Medicines"
                    value={stats?.total_medicines || 0}
                    subtitle="Unique items in stock"
                    icon={ArchiveBoxIcon}
                    color="purple"
                />
                <StatCard
                    title="Low Stock Alert"
                    value={stats?.low_stock_count || 0}
                    subtitle="Items need reorder"
                    icon={ExclamationTriangleIcon}
                    color="yellow"
                />
            </div>

            {/* Alert Stats */}
            <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-2">
                <StatCard
                    title="Expiring Soon (30 days)"
                    value={stats?.expiring_soon_count || 0}
                    subtitle="Action required"
                    icon={ClockIcon}
                    color="orange"
                />
                <StatCard
                    title="Expired Items"
                    value={stats?.expired_count || 0}
                    subtitle="Remove from inventory"
                    icon={ExclamationTriangleIcon}
                    color="red"
                />
            </div>

            {/* Charts Section - Enhanced with 3 columns */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Monthly Revenue Trend - Spans 2 columns */}
                <div className="card lg:col-span-2">
                    <div className="flex justify-between items-center mb-4">
                        <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                            <ArrowTrendingUpIcon className="h-5 w-5 mr-2 text-green-600" />
                            Revenue Trend
                        </h3>
                        <span className="text-sm text-gray-500">{timeRange} months</span>
                    </div>
                    <div className="h-80">
                        <ResponsiveContainer width="100%" height="100%">
                            <AreaChart data={monthlyRevenue}>
                                <defs>
                                    <linearGradient id="colorRevenue" x1="0" y1="0" x2="0" y2="1">
                                        <stop offset="5%" stopColor="#10b981" stopOpacity={0.8} />
                                        <stop offset="95%" stopColor="#10b981" stopOpacity={0.1} />
                                    </linearGradient>
                                </defs>
                                <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
                                <XAxis
                                    dataKey="month_name"
                                    tick={{ fontSize: 12, fill: '#6b7280' }}
                                    tickLine={{ stroke: '#d1d5db' }}
                                />
                                <YAxis
                                    tick={{ fontSize: 12, fill: '#6b7280' }}
                                    tickLine={{ stroke: '#d1d5db' }}
                                    tickFormatter={(value) => `₹${value.toLocaleString()}`}
                                />
                                <Tooltip
                                    formatter={(value) => [`₹${value.toLocaleString()}`, 'Revenue']}
                                    contentStyle={{
                                        backgroundColor: '#fff',
                                        border: '1px solid #e5e7eb',
                                        borderRadius: '8px',
                                        boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)'
                                    }}
                                    labelStyle={{ color: '#374151', fontWeight: 'bold' }}
                                />
                                <Area
                                    type="monotone"
                                    dataKey="total_revenue"
                                    stroke="#10b981"
                                    strokeWidth={3}
                                    fill="url(#colorRevenue)"
                                />
                            </AreaChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Inventory Health Pie Chart */}
                <div className="card">
                    <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                        <ChartPieIcon className="h-5 w-5 mr-2 text-blue-600" />
                        Inventory Health
                    </h3>
                    <div className="h-80">
                        {inventoryHealthData.length > 0 ? (
                            <ResponsiveContainer width="100%" height="100%">
                                <PieChart>
                                    <Pie
                                        data={inventoryHealthData}
                                        cx="50%"
                                        cy="50%"
                                        labelLine={false}
                                        label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                                        outerRadius={80}
                                        fill="#8884d8"
                                        dataKey="value"
                                    >
                                        {inventoryHealthData.map((entry, index) => (
                                            <Cell key={`cell-${index}`} fill={entry.color} />
                                        ))}
                                    </Pie>
                                    <Tooltip
                                        contentStyle={{
                                            backgroundColor: '#fff',
                                            border: '1px solid #e5e7eb',
                                            borderRadius: '8px'
                                        }}
                                    />
                                    <Legend
                                        verticalAlign="bottom"
                                        height={36}
                                        iconType="circle"
                                    />
                                </PieChart>
                            </ResponsiveContainer>
                        ) : (
                            <div className="flex items-center justify-center h-full text-gray-500">
                                No inventory data available
                            </div>
                        )}
                    </div>
                </div>
            </div>

            {/* Top Selling Medicines */}
            <div className="card">
                <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                    <ChartBarIcon className="h-5 w-5 mr-2 text-purple-600" />
                    Top Selling Medicines (Last 30 Days)
                </h3>
                <div className="h-96">
                    {topMedicines && topMedicines.length > 0 ? (
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={topMedicines} layout="vertical">
                                <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
                                <XAxis
                                    type="number"
                                    tick={{ fontSize: 12, fill: '#6b7280' }}
                                />
                                <YAxis
                                    dataKey="medicine_name"
                                    type="category"
                                    width={150}
                                    tick={{ fontSize: 11, fill: '#6b7280' }}
                                />
                                <Tooltip
                                    formatter={(value, name) => [value, name === 'total_sold' ? 'Units Sold' : 'Revenue']}
                                    contentStyle={{
                                        backgroundColor: '#fff',
                                        border: '1px solid #e5e7eb',
                                        borderRadius: '8px',
                                        boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)'
                                    }}
                                    labelStyle={{ color: '#374151', fontWeight: 'bold' }}
                                />
                                <Bar dataKey="total_sold" fill="#8b5cf6" radius={[0, 8, 8, 0]} />
                            </BarChart>
                        </ResponsiveContainer>
                    ) : (
                        <div className="flex items-center justify-center h-full text-gray-500">
                            No sales data available for the last 30 days
                        </div>
                    )}
                </div>
            </div>

            {/* Recent Sales Table - Enhanced */}
            <div className="card">
                <div className="flex items-center justify-between mb-6">
                    <h3 className="text-lg font-semibold text-gray-900 flex items-center">
                        <ShoppingBagIcon className="h-5 w-5 mr-2 text-green-600" />
                        Recent Sales Transactions
                    </h3>
                    <span className="text-sm text-gray-500">Last 10 transactions</span>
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
                                    Date & Time
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Sold By
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Status
                                </th>
                            </tr>
                        </thead>
                        <tbody className="bg-white divide-y divide-gray-200">
                            {recentSales.map((sale) => (
                                <tr key={sale.id} className="hover:bg-gray-50 transition-colors">
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <span className="text-sm font-medium text-blue-600">{sale.invoice_no}</span>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                        {sale.customer_name || 'Walk-in Customer'}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <span className="text-sm font-semibold text-green-600">
                                            ₹{sale.total_amount.toFixed(2)}
                                        </span>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {new Date(sale.sold_at).toLocaleDateString('en-IN', {
                                            year: 'numeric',
                                            month: 'short',
                                            day: 'numeric',
                                            hour: '2-digit',
                                            minute: '2-digit'
                                        })}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {sale.sold_by}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                                            Completed
                                        </span>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                    {recentSales.length === 0 && (
                        <div className="text-center py-12">
                            <ShoppingBagIcon className="mx-auto h-12 w-12 text-gray-400" />
                            <p className="mt-2 text-sm text-gray-500">No recent sales found</p>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Dashboard;