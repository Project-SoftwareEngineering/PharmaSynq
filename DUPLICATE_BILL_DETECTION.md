# Duplicate Bill Detection Feature

## Overview
This feature detects when a wholesaler bill with the same bill number is being uploaded again and warns the user with an option to proceed or cancel.

## Implementation Details

### Backend Changes

#### 1. New Endpoint: Check Duplicate Bill
**Endpoint:** `GET /api/wholesaler-bills/check-duplicate/{bill_no}`

This endpoint checks if a bill with the specified bill number already exists in the database.

**Response:**
```json
{
  "is_duplicate": true,
  "count": 1,
  "message": "A bill with number 'BILL-12345' already exists in the system.",
  "existing_bills": [
    {
      "id": 1,
      "wholesaler_name": "ABC Pharma",
      "purchase_date": "2025-11-01",
      "total_amount": 15000.00,
      "created_at": "2025-11-01T10:30:00"
    }
  ]
}
```

#### 2. Updated Upload OCR Endpoint
**Endpoint:** `POST /api/wholesaler-bills/upload-ocr`

Now checks for duplicate bills during the OCR extraction process and includes duplicate detection information in the response.

**Enhanced Response:**
```json
{
  "medicines": [...],
  "bill_no": "BILL-12345",
  "wholesaler_name": "ABC Pharma",
  "purchase_date": "2025-11-08",
  "is_duplicate": true,
  "duplicate_info": {
    "count": 1,
    "message": "Warning: A bill with number 'BILL-12345' already exists in the system.",
    "existing_bills": [...]
  },
  "uploaded_file_path": "/uploads/bills/bill_xyz.pdf"
}
```

#### 3. Updated Confirm OCR Endpoint
**Endpoint:** `POST /api/wholesaler-bills/confirm-ocr?force={true|false}`

Now accepts a `force` query parameter (default: `false`). When `force=false`, it will reject duplicate bills with a 409 Conflict error. When `force=true`, it allows duplicate bills to be processed.

**Error Response (when duplicate detected and force=false):**
```json
{
  "detail": {
    "error": "duplicate_bill",
    "message": "A bill with number 'BILL-12345' already exists. Set force=true to proceed anyway.",
    "count": 1,
    "existing_bills": [...]
  }
}
```

#### 4. Schema Updates
Updated `OCRExtractedData` schema in `backend/app/schemas/__init__.py`:
```python
class OCRExtractedData(BaseModel):
    medicines: List[OCRResult]
    bill_no: Optional[str] = None
    wholesaler_name: Optional[str] = None
    purchase_date: Optional[date] = None
    is_duplicate: Optional[bool] = False
    duplicate_info: Optional[dict] = None
    uploaded_file_path: Optional[str] = None
```

### Frontend Changes

#### 1. New Component: DuplicateBillModal
**File:** `frontend/src/components/DuplicateBillModal.js`

A reusable modal component that displays duplicate bill warnings with detailed information about existing bills. Features:
- Warning icon and message
- Details of existing bills (wholesaler name, date, amount)
- Action buttons: "Yes, Continue Anyway" and "Cancel"
- Overlay to prevent background interaction

#### 2. Updated AddWholesalerBill Page
**File:** `frontend/src/pages/AddWholesalerBill.js`

Enhanced with duplicate detection logic:

**New State Variables:**
- `showDuplicateModal`: Controls modal visibility
- `duplicateInfo`: Stores duplicate bill information

**New Functions:**
- `handleDuplicateConfirm()`: Called when user confirms to proceed with duplicate from upload step
- `handleDuplicateCancel()`: Called when user cancels and wants to upload different bill
- `handleConfirmWithForce()`: Called when user confirms to proceed with duplicate from confirmation step

**Updated Functions:**
- `handleFileUpload()`: Now checks for duplicates after OCR extraction and shows modal if detected
- `handleConfirmData()`: Now accepts `forceDuplicate` parameter and handles 409 errors
- `resetForm()`: Clears duplicate-related state

#### 3. Updated Service Layer
**File:** `frontend/src/services/index.js`

Enhanced `wholesalerBillService`:
- `confirmOCRData(extractedData, force = false)`: Added force parameter
- `checkDuplicate(billNo)`: New method to manually check for duplicates

## User Flow

### Scenario 1: Duplicate Detected After Upload
1. User uploads a wholesaler bill
2. System performs OCR extraction
3. System detects duplicate bill number
4. Modal appears with warning and existing bill details
5. User has two options:
   - **Continue**: Proceeds to review step
   - **Cancel**: Returns to upload step, can upload different bill

### Scenario 2: Duplicate Detected During Confirmation
1. User uploads a bill (duplicate check passed or skipped)
2. User reviews and edits extracted data
3. User clicks "Confirm & Save"
4. Backend detects duplicate and returns 409 error
5. Modal appears with warning
6. User has two options:
   - **Continue**: Re-submits with `force=true` parameter
   - **Cancel**: Stays on review page to make changes

### Scenario 3: No Duplicate Detected
1. User uploads a bill
2. System performs OCR extraction
3. No duplicate detected
4. Proceeds directly to review step
5. User confirms and data is saved

## Benefits

1. **Prevents Accidental Duplicates**: Warns users before processing duplicate bills
2. **Flexibility**: Allows intentional duplicate entries when needed (e.g., multiple shipments from same bill)
3. **Transparency**: Shows detailed information about existing bills
4. **User Control**: Lets users decide whether to proceed or cancel
5. **Data Integrity**: Helps maintain cleaner database records

## Testing

### Test Case 1: Upload New Bill
- Upload a bill with unique bill number
- Should proceed without warnings

### Test Case 2: Upload Duplicate Bill
- Upload a bill with existing bill number
- Should show duplicate warning modal
- Test both "Continue" and "Cancel" actions

### Test Case 3: Force Duplicate Through
- Upload duplicate bill
- Choose "Continue" on warning
- Should successfully save the duplicate bill

### Test Case 4: Backend Validation
- Try to confirm OCR data with duplicate bill_no and force=false
- Should receive 409 Conflict error

## Future Enhancements

1. Add option to view/compare existing bill details before deciding
2. Implement bill merging functionality
3. Add settings to control duplicate detection behavior
4. Log duplicate attempts for audit purposes
5. Add batch number checking for more granular duplicate detection
