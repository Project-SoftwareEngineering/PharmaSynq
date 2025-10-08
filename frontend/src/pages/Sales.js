import React, { useState, useEffect } from 'react';
import {
    PlusIcon,
    MinusIcon,
    MagnifyingGlassIcon,
    ShoppingCartIcon,
    DocumentArrowUpIcon
} from '@heroicons/react/24/outline';
import { medicineService, salesService } from '../services';
import { toast } from 'react-hot-toast';

const Sales = () => {
    const [medicines, setMedicines] = useState([]);
    const [cart, setCart] = useState([]);
    const [searchQuery, setSearchQuery] = useState('');
    const [customerName, setCustomerName] = useState('');
    const [customerPhone, setCustomerPhone] = useState('');
    const [discount, setDiscount] = useState(0);
    const [prescriptionFile, setPrescriptionFile] = useState(null);
    const [loading, setLoading] = useState(false);
    const [searching, setSearching] = useState(false);

    const searchMedicines = async (query) => {
        if (!query.trim()) {
            setMedicines([]);
            return;
        }

        try {
            setSearching(true);
            const data = await medicineService.search({
                query: query,
                in_stock_only: true
            });
            setMedicines(data);
        } catch (error) {
            toast.error('Failed to search medicines');
            console.error('Error searching medicines:', error);
        } finally {
            setSearching(false);
        }
    };

    useEffect(() => {
        const debounceTimer = setTimeout(() => {
            searchMedicines(searchQuery);
        }, 300);

        return () => clearTimeout(debounceTimer);
    }, [searchQuery]);

    const addToCart = (medicine) => {
        const existingItem = cart.find(item => item.medicine_id === medicine.id);

        if (existingItem) {
            if (existingItem.quantity >= medicine.quantity_in_stock) {
                toast.error('Cannot add more items than available in stock');
                return;
            }

            setCart(cart.map(item =>
                item.medicine_id === medicine.id
                    ? { ...item, quantity: item.quantity + 1 }
                    : item
            ));
        } else {
            const cartItem = {
                medicine_id: medicine.id,
                medicine_name: medicine.medicine_name,
                batch_no: medicine.batch_no,
                quantity: 1,
                selling_price_per_unit: medicine.mrp, // MRP is the final price
                max_quantity: medicine.quantity_in_stock,
                is_prescription_required: medicine.is_prescription_required,
                tax_percentage: 5, // Fixed 5% tax rate
                discount_percentage: medicine.discount_percentage || 0
            };
            setCart([...cart, cartItem]);
        }
        toast.success(`${medicine.medicine_name} added to cart`);
    };

    const updateCartItemQuantity = (medicineId, newQuantity) => {
        if (newQuantity <= 0) {
            removeFromCart(medicineId);
            return;
        }

        const item = cart.find(item => item.medicine_id === medicineId);
        if (newQuantity > item.max_quantity) {
            toast.error('Quantity exceeds available stock');
            return;
        }

        setCart(cart.map(item =>
            item.medicine_id === medicineId
                ? { ...item, quantity: newQuantity }
                : item
        ));
    };

    const removeFromCart = (medicineId) => {
        setCart(cart.filter(item => item.medicine_id !== medicineId));
    };

    const calculateCartTotals = () => {
        let subtotal = 0;
        let totalTax = 0;

        cart.forEach(item => {
            // MRP is the final price, calculate base amount: Base = MRP ÷ 1.05
            const mrpPerUnit = item.selling_price_per_unit;
            const totalMrp = mrpPerUnit * item.quantity;

            // Apply discount on MRP first
            const discountAmount = totalMrp * (item.discount_percentage / 100);
            const mrpAfterDiscount = totalMrp - discountAmount;

            // Calculate base amount from discounted MRP (Base = MRP ÷ 1.05)
            const baseAmount = mrpAfterDiscount / 1.05;

            // Tax is 5% of base amount
            const taxAmount = baseAmount * 0.05;

            subtotal += baseAmount;
            totalTax += taxAmount;
        });

        const totalAfterTax = subtotal + totalTax;
        const finalTotal = totalAfterTax - discount;

        return {
            subtotal: subtotal.toFixed(2),
            tax: totalTax.toFixed(2),
            totalAfterTax: totalAfterTax.toFixed(2),
            discount: discount.toFixed(2),
            finalTotal: Math.max(0, finalTotal).toFixed(2)
        };
    };

    const requiresPrescription = cart.some(item => item.is_prescription_required);

    const handleCheckout = async () => {
        if (cart.length === 0) {
            toast.error('Cart is empty');
            return;
        }

        if (requiresPrescription && !prescriptionFile) {
            toast.error('Prescription required for controlled medicines');
            return;
        }

        try {
            setLoading(true);

            const saleData = {
                customer_name: customerName || null,
                customer_phone: customerPhone || null,
                prescription_uploaded: !!prescriptionFile,
                discount_applied: discount,
                items: cart.map(item => ({
                    medicine_id: item.medicine_id,
                    batch_no: item.batch_no,
                    quantity_sold: item.quantity,
                    selling_price_per_unit: item.selling_price_per_unit,
                    tax_percentage: item.tax_percentage,
                    discount_percentage: item.discount_percentage
                }))
            };

            const sale = await salesService.create(saleData);

            // Upload prescription if provided
            if (prescriptionFile) {
                try {
                    await salesService.uploadPrescription(sale.id, prescriptionFile);
                } catch (error) {
                    console.error('Failed to upload prescription:', error);
                    toast.error('Sale completed but prescription upload failed');
                }
            }

            toast.success(`Sale completed! Invoice: ${sale.invoice_no}`);

            // Reset form
            setCart([]);
            setCustomerName('');
            setCustomerPhone('');
            setDiscount(0);
            setPrescriptionFile(null);
            setSearchQuery('');
            setMedicines([]);

        } catch (error) {
            toast.error(error.response?.data?.detail || 'Failed to process sale');
            console.error('Checkout error:', error);
        } finally {
            setLoading(false);
        }
    };

    const totals = calculateCartTotals();

    return (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Medicine Search & Selection */}
            <div className="lg:col-span-2 space-y-6">
                <div>
                    <h1 className="text-2xl font-bold text-gray-900">Point of Sale</h1>
                    <p className="mt-1 text-sm text-gray-500">
                        Search and add medicines to cart
                    </p>
                </div>

                {/* Search */}
                <div className="card">
                    <div className="relative">
                        <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                            <MagnifyingGlassIcon className="h-5 w-5 text-gray-400" />
                        </div>
                        <input
                            type="text"
                            className="input-field pl-10"
                            placeholder="Search medicines by name or salt..."
                            value={searchQuery}
                            onChange={(e) => setSearchQuery(e.target.value)}
                        />
                    </div>
                </div>

                {/* Search Results */}
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-4">Search Results</h3>
                    {searching ? (
                        <div className="text-center py-4">
                            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600 mx-auto"></div>
                        </div>
                    ) : medicines.length > 0 ? (
                        <div className="space-y-3">
                            {medicines.map((medicine) => (
                                <div key={medicine.id} className="flex items-center justify-between p-3 border rounded-lg hover:bg-gray-50">
                                    <div className="flex-1">
                                        <div className="font-medium text-gray-900">{medicine.medicine_name}</div>
                                        <div className="text-sm text-gray-500">
                                            {medicine.salt_name} | Batch: {medicine.batch_no}
                                        </div>
                                        <div className="text-sm text-gray-500">
                                            Stock: {medicine.quantity_in_stock} | MRP: ₹{medicine.mrp}
                                        </div>
                                        {medicine.is_prescription_required && (
                                            <span className="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-blue-100 text-blue-800 mt-1">
                                                Prescription Required
                                            </span>
                                        )}
                                    </div>
                                    <button
                                        onClick={() => addToCart(medicine)}
                                        className="btn-primary"
                                        disabled={medicine.quantity_in_stock === 0}
                                    >
                                        <PlusIcon className="h-4 w-4" />
                                    </button>
                                </div>
                            ))}
                        </div>
                    ) : searchQuery ? (
                        <div className="text-center py-8 text-gray-500">
                            No medicines found for "{searchQuery}"
                        </div>
                    ) : (
                        <div className="text-center py-8 text-gray-500">
                            Start typing to search medicines
                        </div>
                    )}
                </div>
            </div>

            {/* Cart & Checkout */}
            <div className="space-y-6">
                {/* Cart */}
                <div className="card">
                    <div className="flex items-center justify-between mb-4">
                        <h3 className="text-lg font-medium text-gray-900">Cart</h3>
                        <ShoppingCartIcon className="h-5 w-5 text-gray-400" />
                    </div>

                    {cart.length === 0 ? (
                        <div className="text-center py-8 text-gray-500">
                            Cart is empty
                        </div>
                    ) : (
                        <div className="space-y-3">
                            {cart.map((item) => (
                                <div key={item.medicine_id} className="border rounded-lg p-3">
                                    <div className="font-medium text-sm text-gray-900">{item.medicine_name}</div>
                                    <div className="text-xs text-gray-500 mb-2">Batch: {item.batch_no}</div>

                                    <div className="flex items-center justify-between">
                                        <div className="flex items-center space-x-2">
                                            <button
                                                onClick={() => updateCartItemQuantity(item.medicine_id, item.quantity - 1)}
                                                className="p-1 rounded-full hover:bg-gray-100"
                                            >
                                                <MinusIcon className="h-4 w-4" />
                                            </button>
                                            <span className="text-sm font-medium">{item.quantity}</span>
                                            <button
                                                onClick={() => updateCartItemQuantity(item.medicine_id, item.quantity + 1)}
                                                className="p-1 rounded-full hover:bg-gray-100"
                                            >
                                                <PlusIcon className="h-4 w-4" />
                                            </button>
                                        </div>
                                        <div className="text-sm font-medium">
                                            ₹{(item.selling_price_per_unit * item.quantity).toFixed(2)}
                                        </div>
                                    </div>

                                    <button
                                        onClick={() => removeFromCart(item.medicine_id)}
                                        className="text-xs text-red-600 hover:text-red-800 mt-2"
                                    >
                                        Remove
                                    </button>
                                </div>
                            ))}
                        </div>
                    )}
                </div>

                {/* Customer Details */}
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-4">Customer Details</h3>
                    <div className="space-y-3">
                        <div>
                            <label className="block text-sm font-medium text-gray-700 mb-1">
                                Name (Optional)
                            </label>
                            <input
                                type="text"
                                className="input-field"
                                value={customerName}
                                onChange={(e) => setCustomerName(e.target.value)}
                                placeholder="Customer name"
                            />
                        </div>
                        <div>
                            <label className="block text-sm font-medium text-gray-700 mb-1">
                                Phone (Optional)
                            </label>
                            <input
                                type="tel"
                                className="input-field"
                                value={customerPhone}
                                onChange={(e) => setCustomerPhone(e.target.value)}
                                placeholder="Customer phone"
                            />
                        </div>
                    </div>
                </div>

                {/* Prescription Upload */}
                {requiresPrescription && (
                    <div className="card">
                        <h3 className="text-lg font-medium text-gray-900 mb-4">
                            Prescription Required
                        </h3>
                        <div className="border-2 border-dashed border-gray-300 rounded-lg p-4">
                            <div className="text-center">
                                <DocumentArrowUpIcon className="mx-auto h-12 w-12 text-gray-400" />
                                <div className="mt-2">
                                    <label htmlFor="prescription" className="cursor-pointer">
                                        <span className="mt-2 block text-sm font-medium text-gray-900">
                                            Upload prescription
                                        </span>
                                        <input
                                            id="prescription"
                                            type="file"
                                            className="sr-only"
                                            accept=".pdf,.jpg,.jpeg,.png"
                                            onChange={(e) => setPrescriptionFile(e.target.files[0])}
                                        />
                                    </label>
                                </div>
                                {prescriptionFile && (
                                    <div className="mt-2 text-sm text-green-600">
                                        ✓ {prescriptionFile.name}
                                    </div>
                                )}
                            </div>
                        </div>
                    </div>
                )}

                {/* Discount */}
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-4">Discount</h3>
                    <div>
                        <label className="block text-sm font-medium text-gray-700 mb-1">
                            Discount Amount (₹)
                        </label>
                        <input
                            type="number"
                            className="input-field"
                            value={discount}
                            onChange={(e) => setDiscount(parseFloat(e.target.value) || 0)}
                            min="0"
                            step="0.01"
                        />
                    </div>
                </div>

                {/* Totals */}
                {cart.length > 0 && (
                    <div className="card">
                        <h3 className="text-lg font-medium text-gray-900 mb-4">Order Summary</h3>
                        <div className="space-y-2 text-sm">
                            <div className="flex justify-between">
                                <span>Subtotal:</span>
                                <span>₹{totals.subtotal}</span>
                            </div>
                            <div className="flex justify-between">
                                <span>Tax:</span>
                                <span>₹{totals.tax}</span>
                            </div>
                            <div className="flex justify-between">
                                <span>Discount:</span>
                                <span>-₹{totals.discount}</span>
                            </div>
                            <div className="border-t pt-2 flex justify-between font-medium">
                                <span>Total:</span>
                                <span>₹{totals.finalTotal}</span>
                            </div>
                        </div>

                        <button
                            onClick={handleCheckout}
                            disabled={loading || cart.length === 0 || (requiresPrescription && !prescriptionFile)}
                            className="btn-success w-full mt-4"
                        >
                            {loading ? 'Processing...' : 'Complete Sale'}
                        </button>
                    </div>
                )}
            </div>
        </div>
    );
};

export default Sales;