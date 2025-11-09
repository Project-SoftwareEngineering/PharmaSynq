import React from 'react';
import { ExclamationTriangleIcon, XMarkIcon } from '@heroicons/react/24/outline';

const DuplicateBillModal = ({ isOpen, onClose, onConfirm, duplicateInfo }) => {
    if (!isOpen) return null;

    return (
        <div className="fixed inset-0 z-50 overflow-y-auto" aria-labelledby="modal-title" role="dialog" aria-modal="true">
            <div className="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">
                {/* Background overlay */}
                <div
                    className="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
                    aria-hidden="true"
                    onClick={onClose}
                ></div>

                {/* Center modal */}
                <span className="hidden sm:inline-block sm:align-middle sm:h-screen" aria-hidden="true">&#8203;</span>

                {/* Modal panel */}
                <div className="inline-block align-bottom bg-white rounded-lg px-4 pt-5 pb-4 text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full sm:p-6">
                    <div className="absolute top-0 right-0 pt-4 pr-4">
                        <button
                            type="button"
                            className="bg-white rounded-md text-gray-400 hover:text-gray-500 focus:outline-none"
                            onClick={onClose}
                        >
                            <span className="sr-only">Close</span>
                            <XMarkIcon className="h-6 w-6" aria-hidden="true" />
                        </button>
                    </div>

                    <div className="sm:flex sm:items-start">
                        <div className="mx-auto flex-shrink-0 flex items-center justify-center h-12 w-12 rounded-full bg-yellow-100 sm:mx-0 sm:h-10 sm:w-10">
                            <ExclamationTriangleIcon className="h-6 w-6 text-yellow-600" aria-hidden="true" />
                        </div>
                        <div className="mt-3 text-center sm:mt-0 sm:ml-4 sm:text-left w-full">
                            <h3 className="text-lg leading-6 font-medium text-gray-900" id="modal-title">
                                Duplicate Bill Detected
                            </h3>
                            <div className="mt-2">
                                <p className="text-sm text-gray-500">
                                    {duplicateInfo?.message || 'This bill number already exists in the system.'}
                                </p>

                                {duplicateInfo?.existing_bills && duplicateInfo.existing_bills.length > 0 && (
                                    <div className="mt-4 bg-gray-50 rounded-lg p-4">
                                        <p className="text-sm font-medium text-gray-700 mb-2">
                                            Existing bill{duplicateInfo.existing_bills.length > 1 ? 's' : ''} found:
                                        </p>
                                        <div className="space-y-2">
                                            {duplicateInfo.existing_bills.map((bill, index) => (
                                                <div key={index} className="text-sm text-gray-600 border-l-2 border-yellow-400 pl-3">
                                                    <div><strong>Wholesaler:</strong> {bill.wholesaler_name}</div>
                                                    <div><strong>Date:</strong> {new Date(bill.purchase_date).toLocaleDateString()}</div>
                                                    <div><strong>Amount:</strong> ₹{bill.total_amount?.toFixed(2)}</div>
                                                </div>
                                            ))}
                                        </div>
                                    </div>
                                )}

                                <div className="mt-4 bg-blue-50 border-l-4 border-blue-400 p-3">
                                    <p className="text-sm text-blue-700">
                                        <strong>Do you want to continue?</strong>
                                        <br />
                                        If you continue, the duplicate bill and its items will be added to the inventory.
                                    </p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div className="mt-5 sm:mt-4 sm:flex sm:flex-row-reverse">
                        <button
                            type="button"
                            className="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-yellow-600 text-base font-medium text-white hover:bg-yellow-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-yellow-500 sm:ml-3 sm:w-auto sm:text-sm"
                            onClick={onConfirm}
                        >
                            Yes, Continue Anyway
                        </button>
                        <button
                            type="button"
                            className="mt-3 w-full inline-flex justify-center rounded-md border border-gray-300 shadow-sm px-4 py-2 bg-white text-base font-medium text-gray-700 hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 sm:mt-0 sm:w-auto sm:text-sm"
                            onClick={onClose}
                        >
                            Cancel
                        </button>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default DuplicateBillModal;
