import React, { useState, useEffect } from 'react';
import {
    ChartBarIcon,
    CurrencyDollarIcon,
    ArrowTrendingUpIcon,
    ArrowTrendingDownIcon,
    CubeIcon,
    ShoppingCartIcon,
    CalendarIcon,
    DocumentChartBarIcon
} from '@heroicons/react/24/outline';
import {
    LineChart, Line, BarChart, Bar, PieChart, Pie, Cell,
    AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip,
    Legend, ResponsiveContainer
} from 'recharts';
import { analyticsService } from '../services';

const COLORS = {
    primary: '#3B82F6',
    success: '#10B981',
    warning: '#F59E0B',
    danger: '#EF4444',
    purple: '#8B5CF6',
    pink: '#EC4899',
    indigo: '#6366F1',
    teal: '#14B8A6'
};

const Analytics = () => {
    const [loading, setLoading] = useState(true);
    const [profitData, setProfitData] = useState(null);
    const [salesTrends, setSalesTrends] = useState(null);
    const [inventoryValue, setInventoryValue] = useState(null);
    const [purchaseData, setPurchaseData] = useState(null);
    const [performanceMetrics, setPerformanceMetrics] = useState(null);

    // Date range state
    const [dateRange, setDateRange] = useState({
        start: new Date(Date.now() - 30 * 24 * 60 * 60 * 1000).toISOString().split('T')[0],
        end: new Date().toISOString().split('T')[0]
    });

    // Trend period state
    const [trendPeriod, setTrendPeriod] = useState('daily');
    const [trendDays, setTrendDays] = useState(30);

    useEffect(() => {
        loadAnalyticsData();
    }, [dateRange, trendPeriod, trendDays]);

    const loadAnalyticsData = async () => {
        setLoading(true);
        try {
            const [profit, trends, inventory, purchase, metrics] = await Promise.all([
                analyticsService.getProfitAnalysis(dateRange.start, dateRange.end),
                analyticsService.getSalesTrends(trendPeriod, trendDays),
                analyticsService.getInventoryValue(),
                analyticsService.getPurchaseAnalysis(30),
                analyticsService.getPerformanceMetrics()
            ]);

            setProfitData(profit);
            setSalesTrends(trends);
            setInventoryValue(inventory);
            setPurchaseData(purchase);
            setPerformanceMetrics(metrics);
        } catch (error) {
            console.error('Error loading analytics:', error);
        } finally {
            setLoading(false);
        }
    };

    const formatCurrency = (value) => {
        return new Intl.NumberFormat('en-IN', {
            style: 'currency',
            currency: 'INR',
            minimumFractionDigits: 0,
            maximumFractionDigits: 0
        }).format(value);
    };

    const formatNumber = (value) => {
        return new Intl.NumberFormat('en-IN').format(value);
    };

    const MetricCard = ({ title, value, subtitle, icon: Icon, trend, color = 'blue' }) => {
        const colorClasses = {
            blue: { bg: 'bg-blue-100', text: 'text-blue-600', border: 'border-blue-200' },
            green: { bg: 'bg-green-100', text: 'text-green-600', border: 'border-green-200' },
            yellow: { bg: 'bg-yellow-100', text: 'text-yellow-600', border: 'border-yellow-200' },
            red: { bg: 'bg-red-100', text: 'text-red-600', border: 'border-red-200' },
            purple: { bg: 'bg-purple-100', text: 'text-purple-600', border: 'border-purple-200' },
            indigo: { bg: 'bg-indigo-100', text: 'text-indigo-600', border: 'border-indigo-200' }
        };

        const classes = colorClasses[color];

        return (
            <div className={`bg-white rounded-lg shadow-md p-6 border-l-4 ${classes.border} hover:shadow-lg transition-shadow`}>
                <div className="flex items-center justify-between">
                    <div className="flex-1">
                        <p className="text-sm font-medium text-gray-600">{title}</p>
                        <p className="text-2xl font-bold text-gray-900 mt-2">{value}</p>
                        {subtitle && (
                            <p className="text-sm text-gray-500 mt-1">{subtitle}</p>
                        )}
                        {trend !== undefined && (
                            <div className="flex items-center mt-2">
                                {trend >= 0 ? (
                                    <ArrowTrendingUpIcon className="h-4 w-4 text-green-500 mr-1" />
                                ) : (
                                    <ArrowTrendingDownIcon className="h-4 w-4 text-red-500 mr-1" />
                                )}
                                <span className={`text-sm font-medium ${trend >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                                    {Math.abs(trend).toFixed(1)}%
                                </span>
                                <span className="text-xs text-gray-500 ml-1">vs yesterday</span>
                            </div>
                        )}
                    </div>
                    <div className={`${classes.bg} p-4 rounded-lg`}>
                        <Icon className={`h-8 w-8 ${classes.text}`} />
                    </div>
                </div>
            </div>
        );
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
            </div>
        );
    }

    return (
        <div className="space-y-6">
            {/* Header */}
            <div className="flex items-center justify-between">
                <div>
                    <h1 className="text-3xl font-bold text-gray-900">Advanced Analytics</h1>
                    <p className="mt-1 text-sm text-gray-600">
                        Comprehensive business insights and performance metrics
                    </p>
                </div>
                <button
                    onClick={loadAnalyticsData}
                    className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
                >
                    Refresh Data
                </button>
            </div>

            {/* Performance Metrics */}
            {performanceMetrics && (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                    <MetricCard
                        title="Today's Revenue"
                        value={formatCurrency(performanceMetrics.today.revenue)}
                        subtitle={`${performanceMetrics.today.transactions} transactions`}
                        icon={CurrencyDollarIcon}
                        trend={performanceMetrics.today.growth_vs_yesterday}
                        color="green"
                    />
                    <MetricCard
                        title="This Month"
                        value={formatCurrency(performanceMetrics.this_month.revenue)}
                        subtitle={`${performanceMetrics.this_month.transactions} transactions`}
                        icon={ChartBarIcon}
                        trend={performanceMetrics.this_month.growth_vs_last_month}
                        color="blue"
                    />
                    <MetricCard
                        title="Inventory Items"
                        value={formatNumber(performanceMetrics.inventory_health.total_items)}
                        subtitle={`${performanceMetrics.inventory_health.low_stock_items} low stock`}
                        icon={CubeIcon}
                        color="purple"
                    />
                    <MetricCard
                        title="Expired Items"
                        value={formatNumber(performanceMetrics.inventory_health.expired_items)}
                        subtitle="Needs attention"
                        icon={CalendarIcon}
                        color="red"
                    />
                </div>
            )}

            {/* Profit Analysis Section */}
            {profitData && (
                <div className="bg-white rounded-lg shadow-md p-6">
                    <div className="flex items-center justify-between mb-6">
                        <h2 className="text-xl font-bold text-gray-900">Profit Analysis</h2>
                        <div className="flex items-center space-x-4">
                            <label className="text-sm text-gray-600">From:</label>
                            <input
                                type="date"
                                value={dateRange.start}
                                onChange={(e) => setDateRange({ ...dateRange, start: e.target.value })}
                                className="px-3 py-2 border border-gray-300 rounded-lg text-sm"
                            />
                            <label className="text-sm text-gray-600">To:</label>
                            <input
                                type="date"
                                value={dateRange.end}
                                onChange={(e) => setDateRange({ ...dateRange, end: e.target.value })}
                                className="px-3 py-2 border border-gray-300 rounded-lg text-sm"
                            />
                        </div>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
                        <div className="bg-blue-50 rounded-lg p-4">
                            <p className="text-sm text-gray-600">Total Revenue</p>
                            <p className="text-2xl font-bold text-blue-600">{formatCurrency(profitData.summary.total_revenue)}</p>
                        </div>
                        <div className="bg-red-50 rounded-lg p-4">
                            <p className="text-sm text-gray-600">Total Cost</p>
                            <p className="text-2xl font-bold text-red-600">{formatCurrency(profitData.summary.total_cost)}</p>
                        </div>
                        <div className="bg-green-50 rounded-lg p-4">
                            <p className="text-sm text-gray-600">Total Profit</p>
                            <p className="text-2xl font-bold text-green-600">{formatCurrency(profitData.summary.total_profit)}</p>
                        </div>
                        <div className="bg-purple-50 rounded-lg p-4">
                            <p className="text-sm text-gray-600">Profit Margin</p>
                            <p className="text-2xl font-bold text-purple-600">{profitData.summary.profit_margin_percentage.toFixed(2)}%</p>
                        </div>
                    </div>

                    {/* Top Profitable Medicines */}
                    <div className="mt-6">
                        <h3 className="text-lg font-semibold text-gray-900 mb-4">Top Profitable Medicines</h3>
                        <div className="overflow-x-auto">
                            <table className="min-w-full divide-y divide-gray-200">
                                <thead className="bg-gray-50">
                                    <tr>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Medicine</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Units Sold</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Revenue</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Profit</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Margin</th>
                                    </tr>
                                </thead>
                                <tbody className="bg-white divide-y divide-gray-200">
                                    {profitData.top_profitable_medicines.map((med, idx) => (
                                        <tr key={idx} className="hover:bg-gray-50">
                                            <td className="px-6 py-4">
                                                <div className="text-sm font-medium text-gray-900">{med.medicine_name}</div>
                                                <div className="text-sm text-gray-500">{med.manufacturer}</div>
                                            </td>
                                            <td className="px-6 py-4 text-sm text-gray-900">{formatNumber(med.units_sold)}</td>
                                            <td className="px-6 py-4 text-sm text-gray-900">{formatCurrency(med.revenue)}</td>
                                            <td className="px-6 py-4 text-sm font-medium text-green-600">{formatCurrency(med.profit)}</td>
                                            <td className="px-6 py-4">
                                                <span className="px-2 py-1 text-xs font-semibold text-green-800 bg-green-100 rounded-full">
                                                    {med.profit_margin.toFixed(1)}%
                                                </span>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            )}

            {/* Sales Trends */}
            {salesTrends && (
                <div className="bg-white rounded-lg shadow-md p-6">
                    <div className="flex items-center justify-between mb-6">
                        <h2 className="text-xl font-bold text-gray-900">Sales Trends</h2>
                        <div className="flex items-center space-x-4">
                            <select
                                value={trendPeriod}
                                onChange={(e) => setTrendPeriod(e.target.value)}
                                className="px-3 py-2 border border-gray-300 rounded-lg text-sm"
                            >
                                <option value="daily">Daily</option>
                                <option value="weekly">Weekly</option>
                                <option value="monthly">Monthly</option>
                            </select>
                            <select
                                value={trendDays}
                                onChange={(e) => setTrendDays(Number(e.target.value))}
                                className="px-3 py-2 border border-gray-300 rounded-lg text-sm"
                            >
                                <option value={7}>Last 7 days</option>
                                <option value={30}>Last 30 days</option>
                                <option value={90}>Last 90 days</option>
                                <option value={180}>Last 6 months</option>
                            </select>
                        </div>
                    </div>

                    <ResponsiveContainer width="100%" height={400}>
                        <AreaChart data={salesTrends.data}>
                            <defs>
                                <linearGradient id="colorRevenue" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor={COLORS.primary} stopOpacity={0.8} />
                                    <stop offset="95%" stopColor={COLORS.primary} stopOpacity={0} />
                                </linearGradient>
                                <linearGradient id="colorTransactions" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor={COLORS.success} stopOpacity={0.8} />
                                    <stop offset="95%" stopColor={COLORS.success} stopOpacity={0} />
                                </linearGradient>
                            </defs>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis
                                dataKey={trendPeriod === 'daily' ? 'date' : trendPeriod === 'weekly' ? 'week' : 'month'}
                                tick={{ fontSize: 12 }}
                            />
                            <YAxis yAxisId="left" tick={{ fontSize: 12 }} />
                            <YAxis yAxisId="right" orientation="right" tick={{ fontSize: 12 }} />
                            <Tooltip
                                contentStyle={{ backgroundColor: 'rgba(255, 255, 255, 0.95)', border: '1px solid #ccc' }}
                                formatter={(value, name) => {
                                    if (name === 'Revenue') return [formatCurrency(value), name];
                                    return [formatNumber(value), name];
                                }}
                            />
                            <Legend />
                            <Area
                                yAxisId="left"
                                type="monotone"
                                dataKey="revenue"
                                stroke={COLORS.primary}
                                fillOpacity={1}
                                fill="url(#colorRevenue)"
                                name="Revenue"
                            />
                            <Area
                                yAxisId="right"
                                type="monotone"
                                dataKey="transactions"
                                stroke={COLORS.success}
                                fillOpacity={1}
                                fill="url(#colorTransactions)"
                                name="Transactions"
                            />
                        </AreaChart>
                    </ResponsiveContainer>
                </div>
            )}

            {/* Inventory Value & Purchase Analysis */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {/* Inventory Value */}
                {inventoryValue && (
                    <div className="bg-white rounded-lg shadow-md p-6">
                        <h2 className="text-xl font-bold text-gray-900 mb-6">Inventory Valuation</h2>

                        <div className="space-y-4 mb-6">
                            <div className="flex justify-between items-center p-3 bg-blue-50 rounded-lg">
                                <span className="text-sm font-medium text-gray-700">Cost Value</span>
                                <span className="text-lg font-bold text-blue-600">{formatCurrency(inventoryValue.total_cost_value)}</span>
                            </div>
                            <div className="flex justify-between items-center p-3 bg-green-50 rounded-lg">
                                <span className="text-sm font-medium text-gray-700">MRP Value</span>
                                <span className="text-lg font-bold text-green-600">{formatCurrency(inventoryValue.total_mrp_value)}</span>
                            </div>
                            <div className="flex justify-between items-center p-3 bg-purple-50 rounded-lg">
                                <span className="text-sm font-medium text-gray-700">Potential Profit</span>
                                <span className="text-lg font-bold text-purple-600">{formatCurrency(inventoryValue.potential_profit)}</span>
                            </div>
                            <div className="flex justify-between items-center p-3 bg-yellow-50 rounded-lg">
                                <span className="text-sm font-medium text-gray-700">Slow Moving Items</span>
                                <span className="text-lg font-bold text-yellow-600">{inventoryValue.slow_moving_items}</span>
                            </div>
                        </div>

                        {/* Category Pie Chart */}
                        <h3 className="text-lg font-semibold text-gray-900 mb-4">Value by Category</h3>
                        <ResponsiveContainer width="100%" height={250}>
                            <PieChart>
                                <Pie
                                    data={inventoryValue.category_breakdown}
                                    dataKey="mrp_value"
                                    nameKey="category"
                                    cx="50%"
                                    cy="50%"
                                    outerRadius={80}
                                    label={(entry) => `${entry.category}: ${formatCurrency(entry.mrp_value)}`}
                                >
                                    {inventoryValue.category_breakdown.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={Object.values(COLORS)[index % Object.values(COLORS).length]} />
                                    ))}
                                </Pie>
                                <Tooltip formatter={(value) => formatCurrency(value)} />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                )}

                {/* Purchase Analysis */}
                {purchaseData && (
                    <div className="bg-white rounded-lg shadow-md p-6">
                        <h2 className="text-xl font-bold text-gray-900 mb-6">Purchase Analysis (Last 30 Days)</h2>

                        <div className="grid grid-cols-2 gap-4 mb-6">
                            <div className="p-3 bg-indigo-50 rounded-lg">
                                <p className="text-xs text-gray-600">Total Bills</p>
                                <p className="text-xl font-bold text-indigo-600">{purchaseData.summary.total_bills}</p>
                            </div>
                            <div className="p-3 bg-pink-50 rounded-lg">
                                <p className="text-xs text-gray-600">Total Amount</p>
                                <p className="text-xl font-bold text-pink-600">{formatCurrency(purchaseData.summary.total_amount)}</p>
                            </div>
                            <div className="p-3 bg-teal-50 rounded-lg">
                                <p className="text-xs text-gray-600">Total Quantity</p>
                                <p className="text-xl font-bold text-teal-600">{formatNumber(purchaseData.summary.total_quantity)}</p>
                            </div>
                            <div className="p-3 bg-orange-50 rounded-lg">
                                <p className="text-xs text-gray-600">Avg Bill Value</p>
                                <p className="text-xl font-bold text-orange-600">{formatCurrency(purchaseData.summary.average_bill_value)}</p>
                            </div>
                        </div>

                        {/* Top Wholesalers Bar Chart */}
                        <h3 className="text-lg font-semibold text-gray-900 mb-4">Top Wholesalers</h3>
                        <ResponsiveContainer width="100%" height={250}>
                            <BarChart data={purchaseData.wholesaler_breakdown.slice(0, 5)} layout="vertical">
                                <CartesianGrid strokeDasharray="3 3" />
                                <XAxis type="number" tick={{ fontSize: 12 }} />
                                <YAxis dataKey="wholesaler_name" type="category" width={100} tick={{ fontSize: 11 }} />
                                <Tooltip formatter={(value) => formatCurrency(value)} />
                                <Bar dataKey="total_amount" fill={COLORS.indigo} />
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                )}
            </div>

            {/* Export Section */}
            <div className="bg-white rounded-lg shadow-md p-6">
                <div className="flex items-center justify-between">
                    <div>
                        <h2 className="text-xl font-bold text-gray-900">Export Reports</h2>
                        <p className="text-sm text-gray-600 mt-1">Download comprehensive analytics reports</p>
                    </div>
                    <div className="flex space-x-3">
                        <button className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors flex items-center">
                            <DocumentChartBarIcon className="h-5 w-5 mr-2" />
                            Export to Excel
                        </button>
                        <button className="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors flex items-center">
                            <DocumentChartBarIcon className="h-5 w-5 mr-2" />
                            Export to PDF
                        </button>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Analytics;
