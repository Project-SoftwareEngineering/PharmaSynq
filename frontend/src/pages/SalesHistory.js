import React, { useState, useEffect } from 'react';
import { salesService } from '../services';
import { EyeIcon, DocumentArrowDownIcon } from '@heroicons/react/24/outline';
import { toast } from 'react-hot-toast';

const SalesHistory = () => {
    const [sales, setSales] = useState([]);
    const [loading, setLoading] = useState(true);
    const [selectedSale, setSelectedSale] = useState(null);
    const [showModal, setShowModal] = useState(false);

    useEffect(() => {
        fetchSales();
    }, []);

    const fetchSales = async () => {
        try {
            setLoading(true);
            const data = await salesService.getAll();
            setSales(data);
        } catch (error) {
            toast.error('Failed to load sales history');
            console.error('Error fetching sales:', error);
        } finally {
            setLoading(false);
        }
    };

    const viewSaleDetails = async (saleId) => {
        try {
            const sale = await salesService.getById(saleId);
            setSelectedSale(sale);
            setShowModal(true);
        } catch (error) {
            toast.error('Failed to load sale details');
            console.error('Error fetching sale details:', error);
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
            <div>
                <h1 className="text-2xl font-bold text-gray-900">Sales History</h1>
                <p className="mt-1 text-sm text-gray-500">
                    View all past transactions and generate reports
                </p>
            </div>

            {/* Sales Table */}
            <div className="card">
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
                                    Date & Time
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Amount
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Sold By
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
                            {sales.map((sale) => (
                                <tr key={sale.id}>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                                        {sale.invoice_no}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        <div>
                                            <div>{sale.customer_name || 'Walk-in Customer'}</div>
                                            {sale.customer_phone && (
                                                <div className="text-xs text-gray-400">{sale.customer_phone}</div>
                                            )}
                                        </div>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        <div>
                                            <div>{new Date(sale.sold_at).toLocaleDateString()}</div>
                                            <div className="text-xs text-gray-400">
                                                {new Date(sale.sold_at).toLocaleTimeString()}
                                            </div>
                                        </div>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                        ₹{sale.total_final_amount.toFixed(2)}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {sale.sold_by_user?.name || 'Unknown'}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <div className="flex items-center space-x-2">
                                            <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                                                Completed
                                            </span>
                                            {sale.prescription_uploaded && (
                                                <span className="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                                                    Rx
                                                </span>
                                            )}
                                        </div>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                                        <div className="flex space-x-2">
                                            <button
                                                onClick={() => viewSaleDetails(sale.id)}
                                                className="text-primary-600 hover:text-primary-900"
                                                title="View Details"
                                            >
                                                <EyeIcon className="h-4 w-4" />
                                            </button>
                                            {sale.pdf_path && (
                                                <button
                                                    onClick={() => window.open(`/bills/${sale.pdf_path}`, '_blank')}
                                                    className="text-green-600 hover:text-green-900"
                                                    title="Download Bill"
                                                >
                                                    <DocumentArrowDownIcon className="h-4 w-4" />
                                                </button>
                                            )}
                                        </div>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                    {sales.length === 0 && (
                        <div className="text-center py-8 text-gray-500">
                            No sales found
                        </div>
                    )}
                </div>
            </div>

            {/* Sale Details Modal */}
            {showModal && selectedSale && (
                <div className="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
                    <div className="relative top-20 mx-auto p-5 border w-11/12 md:w-3/4 lg:w-1/2 shadow-lg rounded-md bg-white">
                        <div className="mt-3">
                            <div className="flex justify-between items-center mb-4">
                                <h3 className="text-lg font-medium text-gray-900">
                                    Sale Details - {selectedSale.invoice_no}
                                </h3>
                                <button
                                    onClick={() => setShowModal(false)}
                                    className="text-gray-400 hover:text-gray-600"
                                >
                                    ✕
                                </button>
                            </div>

                            <div className="space-y-4">
                                {/* Customer Info */}
                                <div>
                                    <h4 className="font-medium text-gray-900 mb-2">Customer Information</h4>
                                    <div className="bg-gray-50 p-3 rounded">
                                        <div>Name: {selectedSale.customer_name || 'Walk-in Customer'}</div>
                                        {selectedSale.customer_phone && (
                                            <div>Phone: {selectedSale.customer_phone}</div>
                                        )}
                                    </div>
                                </div>

                                {/* Items */}
                                <div>
                                    <h4 className="font-medium text-gray-900 mb-2">Items</h4>
                                    <div className="overflow-x-auto">
                                        <table className="min-w-full divide-y divide-gray-200">
                                            <thead className="bg-gray-50">
                                                <tr>
                                                    <th className="px-3 py-2 text-left text-xs font-medium text-gray-500 uppercase">
                                                        Medicine
                                                    </th>
                                                    <th className="px-3 py-2 text-left text-xs font-medium text-gray-500 uppercase">
                                                        Qty
                                                    </th>
                                                    <th className="px-3 py-2 text-left text-xs font-medium text-gray-500 uppercase">
                                                        Rate
                                                    </th>
                                                    <th className="px-3 py-2 text-left text-xs font-medium text-gray-500 uppercase">
                                                        Total
                                                    </th>
                                                </tr>
                                            </thead>
                                            <tbody className="divide-y divide-gray-200">
                                                {selectedSale.sales_items?.map((item, index) => (
                                                    <tr key={index}>
                                                        <td className="px-3 py-2 text-sm text-gray-900">
                                                            <div>
                                                                <div className="font-medium">{item.medicine?.medicine_name}</div>
                                                                <div className="text-xs text-gray-500">Batch: {item.batch_no}</div>
                                                            </div>
                                                        </td>
                                                        <td className="px-3 py-2 text-sm text-gray-500">
                                                            {item.quantity_sold}
                                                        </td>
                                                        <td className="px-3 py-2 text-sm text-gray-500">
                                                            ₹{item.selling_price_per_unit.toFixed(2)}
                                                        </td>
                                                        <td className="px-3 py-2 text-sm text-gray-900">
                                                            ₹{item.subtotal.toFixed(2)}
                                                        </td>
                                                    </tr>
                                                ))}
                                            </tbody>
                                        </table>
                                    </div>
                                </div>

                                {/* Totals */}
                                <div>
                                    <h4 className="font-medium text-gray-900 mb-2">Payment Summary</h4>
                                    <div className="bg-gray-50 p-3 rounded space-y-1 text-sm">
                                        <div className="flex justify-between">
                                            <span>Subtotal:</span>
                                            <span>₹{selectedSale.total_before_tax.toFixed(2)}</span>
                                        </div>
                                        <div className="flex justify-between">
                                            <span>Tax:</span>
                                            <span>₹{(selectedSale.total_after_tax - selectedSale.total_before_tax).toFixed(2)}</span>
                                        </div>
                                        <div className="flex justify-between">
                                            <span>Discount:</span>
                                            <span>-₹{selectedSale.discount_applied.toFixed(2)}</span>
                                        </div>
                                        <div className="flex justify-between font-medium border-t pt-1">
                                            <span>Final Total:</span>
                                            <span>₹{selectedSale.total_final_amount.toFixed(2)}</span>
                                        </div>
                                    </div>
                                </div>
                            </div>

                            <div className="flex justify-end space-x-2 mt-6">
                                <button
                                    onClick={() => setShowModal(false)}
                                    className="btn-secondary"
                                >
                                    Close
                                </button>
                                {selectedSale.pdf_path && (
                                    <button
                                        onClick={() => window.open(`/bills/${selectedSale.pdf_path}`, '_blank')}
                                        className="btn-primary"
                                    >
                                        Download Bill
                                    </button>
                                )}
                            </div>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
};

export default SalesHistory;