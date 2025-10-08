import React, { useState, useEffect } from 'react';
import {
    BellIcon,
    ExclamationTriangleIcon,
    ClockIcon,
    CheckIcon,
    PlayIcon
} from '@heroicons/react/24/outline';
import { notificationService } from '../services';
import { toast } from 'react-hot-toast';

const Notifications = () => {
    const [notifications, setNotifications] = useState([]);
    const [stats, setStats] = useState(null);
    const [loading, setLoading] = useState(true);
    const [filter, setFilter] = useState('all'); // all, unread, expiry, low_stock
    const [runningChecks, setRunningChecks] = useState(false);

    useEffect(() => {
        fetchNotifications();
        fetchStats();
    }, [filter]);

    const fetchNotifications = async () => {
        try {
            setLoading(true);
            const unreadOnly = filter === 'unread';
            const data = await notificationService.getAll(unreadOnly);

            let filteredData = data;
            if (filter === 'expiry') {
                filteredData = data.filter(n => n.type === 'expiry');
            } else if (filter === 'low_stock') {
                filteredData = data.filter(n => n.type === 'low_stock');
            }

            setNotifications(filteredData);
        } catch (error) {
            toast.error('Failed to load notifications');
            console.error('Error fetching notifications:', error);
        } finally {
            setLoading(false);
        }
    };

    const fetchStats = async () => {
        try {
            const data = await notificationService.getStats();
            setStats(data);
        } catch (error) {
            console.error('Error fetching notification stats:', error);
        }
    };

    const markAsRead = async (notificationId) => {
        try {
            await notificationService.markAsRead(notificationId);
            toast.success('Notification marked as read');
            fetchNotifications();
            fetchStats();
        } catch (error) {
            toast.error('Failed to mark notification as read');
        }
    };

    const markAllAsRead = async () => {
        try {
            const result = await notificationService.markAllAsRead();
            toast.success(`${result.notifications_created || 'All'} notifications marked as read`);
            fetchNotifications();
            fetchStats();
        } catch (error) {
            toast.error('Failed to mark all notifications as read');
        }
    };

    const runNotificationChecks = async () => {
        try {
            setRunningChecks(true);
            const result = await notificationService.runAllChecks();
            toast.success(`Checks completed! ${result.total_created} new notifications created`);
            fetchNotifications();
            fetchStats();
        } catch (error) {
            toast.error('Failed to run notification checks');
        } finally {
            setRunningChecks(false);
        }
    };

    const getNotificationIcon = (type) => {
        switch (type) {
            case 'expiry':
                return <ClockIcon className="h-5 w-5 text-orange-500" />;
            case 'low_stock':
                return <ExclamationTriangleIcon className="h-5 w-5 text-yellow-500" />;
            default:
                return <BellIcon className="h-5 w-5 text-blue-500" />;
        }
    };

    const getNotificationBadge = (type) => {
        switch (type) {
            case 'expiry':
                return (
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-orange-100 text-orange-800">
                        Expiry Alert
                    </span>
                );
            case 'low_stock':
                return (
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">
                        Low Stock
                    </span>
                );
            default:
                return (
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                        General
                    </span>
                );
        }
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
            </div>
        );
    }

    return (
        <div className="space-y-6">
            {/* Header */}
            <div className="flex justify-between items-center">
                <div>
                    <h1 className="text-2xl font-bold text-gray-900">Notifications</h1>
                    <p className="mt-1 text-sm text-gray-500">
                        Stay updated with inventory alerts and system notifications
                    </p>
                </div>
                <div className="flex space-x-2">
                    <button
                        onClick={runNotificationChecks}
                        disabled={runningChecks}
                        className="btn-secondary flex items-center"
                    >
                        <PlayIcon className="h-4 w-4 mr-2" />
                        {runningChecks ? 'Running...' : 'Run Checks'}
                    </button>
                    <button
                        onClick={markAllAsRead}
                        className="btn-primary flex items-center"
                    >
                        <CheckIcon className="h-4 w-4 mr-2" />
                        Mark All Read
                    </button>
                </div>
            </div>

            {/* Stats Cards */}
            {stats && (
                <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
                    <div className="stat-card border-blue-500">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <BellIcon className="h-8 w-8 text-blue-600" />
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Total Notifications</dt>
                                    <dd className="text-lg font-medium text-gray-900">{stats.total_notifications}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>

                    <div className="stat-card border-red-500">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <ExclamationTriangleIcon className="h-8 w-8 text-red-600" />
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Unread</dt>
                                    <dd className="text-lg font-medium text-gray-900">{stats.unread_notifications}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>

                    <div className="stat-card border-orange-500">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <ClockIcon className="h-8 w-8 text-orange-600" />
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Expiry Alerts</dt>
                                    <dd className="text-lg font-medium text-gray-900">{stats.expiry_notifications}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>

                    <div className="stat-card border-yellow-500">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <ExclamationTriangleIcon className="h-8 w-8 text-yellow-600" />
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">Low Stock</dt>
                                    <dd className="text-lg font-medium text-gray-900">{stats.low_stock_notifications}</dd>
                                </dl>
                            </div>
                        </div>
                    </div>
                </div>
            )}

            {/* Filters */}
            <div className="card">
                <div className="flex space-x-4">
                    <button
                        onClick={() => setFilter('all')}
                        className={`px-3 py-1 rounded-md text-sm font-medium ${filter === 'all'
                                ? 'bg-primary-100 text-primary-800'
                                : 'text-gray-500 hover:text-gray-700'
                            }`}
                    >
                        All
                    </button>
                    <button
                        onClick={() => setFilter('unread')}
                        className={`px-3 py-1 rounded-md text-sm font-medium ${filter === 'unread'
                                ? 'bg-primary-100 text-primary-800'
                                : 'text-gray-500 hover:text-gray-700'
                            }`}
                    >
                        Unread
                    </button>
                    <button
                        onClick={() => setFilter('expiry')}
                        className={`px-3 py-1 rounded-md text-sm font-medium ${filter === 'expiry'
                                ? 'bg-primary-100 text-primary-800'
                                : 'text-gray-500 hover:text-gray-700'
                            }`}
                    >
                        Expiry Alerts
                    </button>
                    <button
                        onClick={() => setFilter('low_stock')}
                        className={`px-3 py-1 rounded-md text-sm font-medium ${filter === 'low_stock'
                                ? 'bg-primary-100 text-primary-800'
                                : 'text-gray-500 hover:text-gray-700'
                            }`}
                    >
                        Low Stock
                    </button>
                </div>
            </div>

            {/* Notifications List */}
            <div className="card">
                <div className="space-y-4">
                    {notifications.length > 0 ? (
                        notifications.map((notification) => (
                            <div
                                key={notification.id}
                                className={`flex items-start space-x-4 p-4 border rounded-lg ${notification.read ? 'bg-gray-50' : 'bg-white border-primary-200'
                                    }`}
                            >
                                <div className="flex-shrink-0 mt-1">
                                    {getNotificationIcon(notification.type)}
                                </div>
                                <div className="flex-1 min-w-0">
                                    <div className="flex items-center justify-between mb-2">
                                        {getNotificationBadge(notification.type)}
                                        <div className="flex items-center space-x-2">
                                            <span className="text-xs text-gray-500">
                                                {new Date(notification.created_at).toLocaleDateString()} {' '}
                                                {new Date(notification.created_at).toLocaleTimeString()}
                                            </span>
                                            {!notification.read && (
                                                <button
                                                    onClick={() => markAsRead(notification.id)}
                                                    className="text-xs text-primary-600 hover:text-primary-800"
                                                >
                                                    Mark as read
                                                </button>
                                            )}
                                        </div>
                                    </div>
                                    <p className={`text-sm ${notification.read ? 'text-gray-600' : 'text-gray-900'}`}>
                                        {notification.message}
                                    </p>
                                    {notification.medicine && (
                                        <div className="mt-2 text-xs text-gray-500">
                                            Related to: {notification.medicine.medicine_name}
                                        </div>
                                    )}
                                </div>
                                {!notification.read && (
                                    <div className="flex-shrink-0">
                                        <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
                                    </div>
                                )}
                            </div>
                        ))
                    ) : (
                        <div className="text-center py-8">
                            <BellIcon className="mx-auto h-12 w-12 text-gray-400" />
                            <h3 className="mt-2 text-sm font-medium text-gray-900">No notifications</h3>
                            <p className="mt-1 text-sm text-gray-500">
                                {filter === 'unread'
                                    ? "You're all caught up! No unread notifications."
                                    : "No notifications found for the selected filter."
                                }
                            </p>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Notifications;