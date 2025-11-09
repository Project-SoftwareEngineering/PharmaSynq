import React, { useState } from 'react';
import {
    DocumentArrowUpIcon,
    CheckCircleIcon,
    XCircleIcon,
    EyeIcon
} from '@heroicons/react/24/outline';
import { wholesalerBillService } from '../services';
import { toast } from 'react-hot-toast';
import DuplicateBillModal from '../components/DuplicateBillModal';

const AddWholesalerBill = () => {
    const [file, setFile] = useState(null);
    const [extractedData, setExtractedData] = useState(null);
    const [loading, setLoading] = useState(false);
    const [step, setStep] = useState(1); // 1: Upload, 2: Review, 3: Confirm
    const [showDuplicateModal, setShowDuplicateModal] = useState(false);
    const [duplicateInfo, setDuplicateInfo] = useState(null);

    const handleFileUpload = async (selectedFile) => {
        if (!selectedFile) return;

        const allowedTypes = ['application/pdf', 'image/jpeg', 'image/jpg', 'image/png'];
        if (!allowedTypes.includes(selectedFile.type)) {
            toast.error('Please upload a PDF or image file (JPG, PNG)');
            return;
        }

        if (selectedFile.size > 10 * 1024 * 1024) { // 10MB limit
            toast.error('File size must be less than 10MB');
            return;
        }

        setFile(selectedFile);

        try {
            setLoading(true);
            const data = await wholesalerBillService.uploadForOCR(selectedFile);
            setExtractedData(data);

            // Check if duplicate bill detected
            if (data.is_duplicate && data.duplicate_info) {
                setDuplicateInfo(data.duplicate_info);
                setShowDuplicateModal(true);
                toast.warning('Duplicate bill detected! Please review the warning.');
            } else {
                setStep(2);
                toast.success('Data extracted successfully! Please review and confirm.');
            }
        } catch (error) {
            toast.error(error.response?.data?.detail || 'Failed to process file');
            console.error('OCR upload error:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleDuplicateConfirm = () => {
        // User confirmed to proceed with duplicate
        setShowDuplicateModal(false);
        setStep(2);
        toast.success('Data extracted successfully! Please review and confirm.');
    };

    const handleDuplicateCancel = () => {
        // User cancelled, reset form
        setShowDuplicateModal(false);
        setDuplicateInfo(null);
        resetForm();
        toast.info('Upload cancelled. You can upload a different bill.');
    };

    const handleConfirmData = async (forceDuplicate = false) => {
        try {
            setLoading(true);
            const result = await wholesalerBillService.confirmOCRData(extractedData, forceDuplicate);
            setStep(3);
            toast.success(`Successfully processed! ${result.medicines_created} medicines added, ${result.medicines_updated} updated.`);
        } catch (error) {
            // Check if it's a duplicate error from backend
            if (error.response?.status === 409 && error.response?.data?.detail?.error === 'duplicate_bill') {
                setDuplicateInfo(error.response.data.detail);
                setShowDuplicateModal(true);
                toast.warning('Duplicate bill detected! Please confirm to proceed.');
            } else {
                toast.error(error.response?.data?.detail || 'Failed to save data');
                console.error('Confirm data error:', error);
            }
        } finally {
            setLoading(false);
        }
    };

    const handleConfirmWithForce = () => {
        // User confirmed to proceed with duplicate from the modal during confirmation
        setShowDuplicateModal(false);
        handleConfirmData(true);
    };

    const handleEditMedicine = (index, field, value) => {
        const updatedMedicines = [...extractedData.medicines];
        updatedMedicines[index] = {
            ...updatedMedicines[index],
            [field]: value
        };
        setExtractedData({
            ...extractedData,
            medicines: updatedMedicines
        });
    };

    const handleRemoveMedicine = (index) => {
        const updatedMedicines = extractedData.medicines.filter((_, i) => i !== index);
        setExtractedData({
            ...extractedData,
            medicines: updatedMedicines
        });
    };

    const resetForm = () => {
        setFile(null);
        setExtractedData(null);
        setStep(1);
        setShowDuplicateModal(false);
        setDuplicateInfo(null);
    };

    if (step === 3) {
        return (
            <div className="max-w-4xl mx-auto">
                <div className="text-center py-12">
                    <CheckCircleIcon className="mx-auto h-16 w-16 text-green-500" />
                    <h2 className="mt-4 text-2xl font-bold text-gray-900">
                        Bill Processed Successfully!
                    </h2>
                    <p className="mt-2 text-gray-600">
                        Your wholesaler bill has been processed and inventory has been updated.
                    </p>
                    <button
                        onClick={resetForm}
                        className="mt-6 btn-primary"
                    >
                        Process Another Bill
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-4xl mx-auto space-y-6">
            {/* Duplicate Bill Modal */}
            <DuplicateBillModal
                isOpen={showDuplicateModal}
                onClose={step === 1 ? handleDuplicateCancel : () => setShowDuplicateModal(false)}
                onConfirm={step === 1 ? handleDuplicateConfirm : handleConfirmWithForce}
                duplicateInfo={duplicateInfo}
            />

            {/* Header */}
            <div>
                <h1 className="text-2xl font-bold text-gray-900">Add Wholesaler Bill</h1>
                <p className="mt-1 text-sm text-gray-500">
                    Upload wholesaler bills to automatically update inventory using OCR
                </p>
            </div>

            {/* Progress Steps */}
            <div className="flex items-center justify-center space-x-8">
                <div className={`flex items-center ${step >= 1 ? 'text-primary-600' : 'text-gray-400'}`}>
                    <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-medium ${step >= 1 ? 'bg-primary-600 text-white' : 'bg-gray-200'
                        }`}>
                        1
                    </div>
                    <span className="ml-2 text-sm font-medium">Upload</span>
                </div>
                <div className={`w-16 h-1 ${step >= 2 ? 'bg-primary-600' : 'bg-gray-200'}`}></div>
                <div className={`flex items-center ${step >= 2 ? 'text-primary-600' : 'text-gray-400'}`}>
                    <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-medium ${step >= 2 ? 'bg-primary-600 text-white' : 'bg-gray-200'
                        }`}>
                        2
                    </div>
                    <span className="ml-2 text-sm font-medium">Review</span>
                </div>
                <div className={`w-16 h-1 ${step >= 3 ? 'bg-primary-600' : 'bg-gray-200'}`}></div>
                <div className={`flex items-center ${step >= 3 ? 'text-primary-600' : 'text-gray-400'}`}>
                    <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-medium ${step >= 3 ? 'bg-primary-600 text-white' : 'bg-gray-200'
                        }`}>
                        3
                    </div>
                    <span className="ml-2 text-sm font-medium">Confirm</span>
                </div>
            </div>

            {/* Step 1: File Upload */}
            {step === 1 && (
                <div className="card">
                    <div className="text-center">
                        <DocumentArrowUpIcon className="mx-auto h-12 w-12 text-gray-400" />
                        <div className="mt-4">
                            <label htmlFor="file-upload" className="cursor-pointer">
                                <span className="mt-2 block text-sm font-medium text-gray-900">
                                    Upload wholesaler bill
                                </span>
                                <input
                                    id="file-upload"
                                    name="file-upload"
                                    type="file"
                                    className="sr-only"
                                    accept=".pdf,.jpg,.jpeg,.png"
                                    onChange={(e) => handleFileUpload(e.target.files[0])}
                                    disabled={loading}
                                />
                            </label>
                        </div>
                        <p className="mt-2 text-xs text-gray-500">
                            PDF, JPG, PNG up to 10MB
                        </p>
                        {loading && (
                            <div className="mt-4">
                                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600 mx-auto"></div>
                                <p className="mt-2 text-sm text-gray-600">Processing file...</p>
                            </div>
                        )}
                    </div>
                </div>
            )}

            {/* Step 2: Review Extracted Data */}
            {step === 2 && extractedData && (
                <div className="space-y-6">
                    {/* Bill Information */}
                    <div className="card">
                        <h3 className="text-lg font-medium text-gray-900 mb-4">Bill Information</h3>
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                            <div>
                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                    Bill Number
                                </label>
                                <input
                                    type="text"
                                    className="input-field"
                                    value={extractedData.bill_no || ''}
                                    onChange={(e) => setExtractedData({
                                        ...extractedData,
                                        bill_no: e.target.value
                                    })}
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                    Wholesaler Name
                                </label>
                                <input
                                    type="text"
                                    className="input-field"
                                    value={extractedData.wholesaler_name || ''}
                                    onChange={(e) => setExtractedData({
                                        ...extractedData,
                                        wholesaler_name: e.target.value
                                    })}
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                    Purchase Date
                                </label>
                                <input
                                    type="date"
                                    className="input-field"
                                    value={extractedData.purchase_date || ''}
                                    onChange={(e) => setExtractedData({
                                        ...extractedData,
                                        purchase_date: e.target.value
                                    })}
                                />
                            </div>
                        </div>
                    </div>

                    {/* Extracted Medicines */}
                    <div className="card">
                        <div className="flex justify-between items-center mb-4">
                            <h3 className="text-lg font-medium text-gray-900">
                                Extracted Medicines ({extractedData.medicines?.length || 0})
                            </h3>
                            <div className="text-sm text-gray-500">
                                Review and edit the extracted data before confirming
                            </div>
                        </div>

                        {extractedData.medicines && extractedData.medicines.length > 0 ? (
                            <div className="space-y-4">
                                {extractedData.medicines.map((medicine, index) => (
                                    <div key={index} className="border rounded-lg p-4 relative">
                                        <button
                                            onClick={() => handleRemoveMedicine(index)}
                                            className="absolute top-2 right-2 text-red-600 hover:text-red-800"
                                        >
                                            <XCircleIcon className="h-5 w-5" />
                                        </button>

                                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Medicine Name *
                                                </label>
                                                <input
                                                    type="text"
                                                    className="input-field"
                                                    value={medicine.medicine_name || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'medicine_name', e.target.value)}
                                                    required
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Salt Name
                                                </label>
                                                <input
                                                    type="text"
                                                    className="input-field"
                                                    value={medicine.salt_name || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'salt_name', e.target.value)}
                                                    placeholder="e.g., Paracetamol"
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Batch Number *
                                                </label>
                                                <input
                                                    type="text"
                                                    className="input-field"
                                                    value={medicine.batch_no || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'batch_no', e.target.value)}
                                                    required
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Quantity *
                                                </label>
                                                <input
                                                    type="number"
                                                    className="input-field"
                                                    value={medicine.quantity || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'quantity', parseInt(e.target.value) || 0)}
                                                    required
                                                    min="1"
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    MRP (₹) *
                                                </label>
                                                <input
                                                    type="number"
                                                    className="input-field"
                                                    value={medicine.mrp || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'mrp', parseFloat(e.target.value) || 0)}
                                                    required
                                                    min="0"
                                                    step="0.01"
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Cost Price (Without Tax)
                                                </label>
                                                <input
                                                    type="number"
                                                    className="input-field"
                                                    value={medicine.cost_price_without_tax || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'cost_price_without_tax', parseFloat(e.target.value) || 0)}
                                                    min="0"
                                                    step="0.01"
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Cost Price (With Tax)
                                                </label>
                                                <input
                                                    type="number"
                                                    className="input-field"
                                                    value={medicine.cost_price_with_tax || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'cost_price_with_tax', parseFloat(e.target.value) || 0)}
                                                    min="0"
                                                    step="0.01"
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Expiry Date *
                                                </label>
                                                <input
                                                    type="date"
                                                    className="input-field"
                                                    value={medicine.expiry_date || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'expiry_date', e.target.value)}
                                                    required
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Manufacturer
                                                </label>
                                                <input
                                                    type="text"
                                                    className="input-field"
                                                    value={medicine.manufacturer || ''}
                                                    onChange={(e) => handleEditMedicine(index, 'manufacturer', e.target.value)}
                                                />
                                            </div>
                                            <div>
                                                <label className="block text-sm font-medium text-gray-700 mb-1">
                                                    Prescription Required
                                                </label>
                                                <select
                                                    className="input-field"
                                                    value={medicine.is_prescription_required ? 'true' : 'false'}
                                                    onChange={(e) => handleEditMedicine(index, 'is_prescription_required', e.target.value === 'true')}
                                                >
                                                    <option value="false">No - Over the Counter</option>
                                                    <option value="true">Yes - Prescription Required</option>
                                                </select>
                                            </div>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        ) : (
                            <div className="text-center py-8 text-gray-500">
                                No medicines extracted from the bill
                            </div>
                        )}
                    </div>

                    {/* Action Buttons */}
                    <div className="flex justify-between">
                        <button
                            onClick={resetForm}
                            className="btn-secondary"
                        >
                            Cancel
                        </button>
                        <button
                            onClick={handleConfirmData}
                            disabled={loading || !extractedData.medicines || extractedData.medicines.length === 0}
                            className="btn-primary"
                        >
                            {loading ? 'Processing...' : 'Confirm & Save'}
                        </button>
                    </div>
                </div>
            )}
        </div>
    );
};

export default AddWholesalerBill;