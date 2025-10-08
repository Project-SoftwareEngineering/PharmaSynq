import React, { useState, useEffect } from 'react';
import {
    PlusIcon,
    MagnifyingGlassIcon,
    PencilIcon,
    TrashIcon,
    ExclamationTriangleIcon,
    ClockIcon
} from '@heroicons/react/24/outline';
import { medicineService } from '../services';
import { toast } from 'react-hot-toast';

const Inventory = () => {
    const [medicines, setMedicines] = useState([]);
    const [loading, setLoading] = useState(true);
    const [searchQuery, setSearchQuery] = useState('');
    const [selectedCategory, setSelectedCategory] = useState('');
    const [categories, setCategories] = useState([]);
    const [showAddModal, setShowAddModal] = useState(false);
    const [editingMedicine, setEditingMedicine] = useState(null);

    useEffect(() => {
        fetchMedicines();
        fetchCategories();
    }, [searchQuery, selectedCategory]);

    const fetchMedicines = async () => {
        try {
            setLoading(true);
            const params = {
                query: searchQuery || undefined,
                category: selectedCategory || undefined,
                in_stock_only: true
            };
            const data = await medicineService.search(params);
            setMedicines(data);
        } catch (error) {
            toast.error('Failed to load medicines');
            console.error('Error fetching medicines:', error);
        } finally {
            setLoading(false);
        }
    };

    const fetchCategories = async () => {
        try {
            const data = await medicineService.getCategories();
            setCategories(data);
        } catch (error) {
            console.error('Error fetching categories:', error);
        }
    };

    const handleDelete = async (id) => {
        if (window.confirm('Are you sure you want to delete this medicine?')) {
            try {
                await medicineService.delete(id);
                toast.success('Medicine deleted successfully');
                fetchMedicines();
            } catch (error) {
                toast.error('Failed to delete medicine');
            }
        }
    };

    const getStockStatus = (medicine) => {
        if (medicine.quantity_in_stock === 0) {
            return { status: 'out-of-stock', color: 'text-red-600', bg: 'bg-red-100' };
        } else if (medicine.quantity_in_stock <= 10) {
            return { status: 'low-stock', color: 'text-yellow-600', bg: 'bg-yellow-100' };
        }
        return { status: 'in-stock', color: 'text-green-600', bg: 'bg-green-100' };
    };

    const getExpiryStatus = (expiryDate) => {
        const today = new Date();
        const expiry = new Date(expiryDate);
        const daysUntilExpiry = Math.ceil((expiry - today) / (1000 * 60 * 60 * 24));

        if (daysUntilExpiry < 0) {
            return { status: 'expired', color: 'text-red-600', bg: 'bg-red-100' };
        } else if (daysUntilExpiry <= 30) {
            return { status: 'expiring-soon', color: 'text-orange-600', bg: 'bg-orange-100' };
        }
        return { status: 'good', color: 'text-green-600', bg: 'bg-green-100' };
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
                    <h1 className="text-2xl font-bold text-gray-900">Inventory Management</h1>
                    <p className="mt-1 text-sm text-gray-500">
                        Manage your medicine inventory and stock levels
                    </p>
                </div>
                <button
                    onClick={() => setShowAddModal(true)}
                    className="btn-primary flex items-center"
                >
                    <PlusIcon className="h-5 w-5 mr-2" />
                    Add Medicine
                </button>
            </div>

            {/* Filters */}
            <div className="card">
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                            Search
                        </label>
                        <div className="relative">
                            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                                <MagnifyingGlassIcon className="h-5 w-5 text-gray-400" />
                            </div>
                            <input
                                type="text"
                                className="input-field pl-10"
                                placeholder="Search medicines..."
                                value={searchQuery}
                                onChange={(e) => setSearchQuery(e.target.value)}
                            />
                        </div>
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                            Category
                        </label>
                        <select
                            className="input-field"
                            value={selectedCategory}
                            onChange={(e) => setSelectedCategory(e.target.value)}
                        >
                            <option value="">All Categories</option>
                            {categories.map((category) => (
                                <option key={category} value={category}>
                                    {category}
                                </option>
                            ))}
                        </select>
                    </div>
                    <div className="flex items-end">
                        <button
                            onClick={fetchMedicines}
                            className="btn-secondary w-full"
                        >
                            Filter
                        </button>
                    </div>
                </div>
            </div>

            {/* Medicines Table */}
            <div className="card">
                <div className="overflow-x-auto">
                    <table className="min-w-full divide-y divide-gray-200">
                        <thead className="bg-gray-50">
                            <tr>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Medicine Details
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Stock
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Price
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Expiry
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Status
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Actions
                                </th>
                            </tr>
                        </thead>
                        <tbody className="bg-white divide-y divide-gray-200">
                            {medicines.map((medicine) => {
                                const stockStatus = getStockStatus(medicine);
                                const expiryStatus = getExpiryStatus(medicine.expiry_date);

                                return (
                                    <tr key={medicine.id}>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <div>
                                                <div className="text-sm font-medium text-gray-900">
                                                    {medicine.medicine_name}
                                                </div>
                                                <div className="text-sm text-gray-500">
                                                    {medicine.salt_name} | Batch: {medicine.batch_no}
                                                </div>
                                                <div className="text-xs text-gray-400">
                                                    {medicine.manufacturer}
                                                </div>
                                            </div>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${stockStatus.bg} ${stockStatus.color}`}>
                                                {medicine.quantity_in_stock} units
                                            </span>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                            <div>MRP: ₹{medicine.mrp}</div>
                                            {medicine.discount_percentage > 0 && (
                                                <div className="text-xs text-green-600">
                                                    {medicine.discount_percentage}% off
                                                </div>
                                            )}
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${expiryStatus.bg} ${expiryStatus.color}`}>
                                                {new Date(medicine.expiry_date).toLocaleDateString()}
                                            </span>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <div className="flex items-center space-x-2">
                                                {medicine.is_prescription_required && (
                                                    <span className="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                                                        Rx Required
                                                    </span>
                                                )}
                                                {stockStatus.status === 'low-stock' && (
                                                    <ExclamationTriangleIcon className="h-4 w-4 text-yellow-500" />
                                                )}
                                                {expiryStatus.status === 'expiring-soon' && (
                                                    <ClockIcon className="h-4 w-4 text-orange-500" />
                                                )}
                                            </div>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                                            <div className="flex space-x-2">
                                                <button
                                                    onClick={() => setEditingMedicine(medicine)}
                                                    className="text-primary-600 hover:text-primary-900"
                                                >
                                                    <PencilIcon className="h-4 w-4" />
                                                </button>
                                                <button
                                                    onClick={() => handleDelete(medicine.id)}
                                                    className="text-red-600 hover:text-red-900"
                                                >
                                                    <TrashIcon className="h-4 w-4" />
                                                </button>
                                            </div>
                                        </td>
                                    </tr>
                                );
                            })}
                        </tbody>
                    </table>
                    {medicines.length === 0 && (
                        <div className="text-center py-8 text-gray-500">
                            No medicines found
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Inventory;