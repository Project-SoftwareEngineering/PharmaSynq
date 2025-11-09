# Quick Reference: Duplicate Bill Detection

## API Endpoints

### 1. Check for Duplicate Bill
```http
GET /api/wholesaler-bills/check-duplicate/{bill_no}
```
**Purpose:** Check if a bill number already exists  
**Parameters:** `bill_no` (string) - The bill number to check  
**Returns:** Duplicate status and existing bill details

### 2. Upload Bill with OCR
```http
POST /api/wholesaler-bills/upload-ocr
Content-Type: multipart/form-data
```
**Purpose:** Upload and extract bill data via OCR  
**Body:** `file` (binary) - Bill image/PDF  
**Returns:** Extracted data + duplicate detection info

### 3. Confirm OCR Data
```http
POST /api/wholesaler-bills/confirm-ocr?force={true|false}
Content-Type: application/json
```
**Purpose:** Save extracted data to database  
**Query Params:**
- `force` (boolean, default: false) - Allow duplicate bills when true
**Body:** OCRExtractedData object  
**Returns:** Success message with created/updated counts

## Frontend Components

### DuplicateBillModal
```javascript
import DuplicateBillModal from '../components/DuplicateBillModal';

<DuplicateBillModal
  isOpen={showModal}
  onClose={handleClose}
  onConfirm={handleConfirm}
  duplicateInfo={duplicateInfo}
/>
```

**Props:**
- `isOpen` (boolean) - Controls modal visibility
- `onClose` (function) - Called when user cancels
- `onConfirm` (function) - Called when user confirms to proceed
- `duplicateInfo` (object) - Contains duplicate bill details

## Service Methods

### Check Duplicate
```javascript
import { wholesalerBillService } from '../services';

const result = await wholesalerBillService.checkDuplicate(billNo);
// Returns: { is_duplicate: boolean, message: string, ... }
```

### Upload with OCR
```javascript
const data = await wholesalerBillService.uploadForOCR(file);
// Check: data.is_duplicate
// Access: data.duplicate_info
```

### Confirm with Force
```javascript
const result = await wholesalerBillService.confirmOCRData(
  extractedData,
  force = true  // Set to true to allow duplicates
);
```

## Common Patterns

### Pattern 1: Check After Upload
```javascript
const handleFileUpload = async (file) => {
  const data = await wholesalerBillService.uploadForOCR(file);
  
  if (data.is_duplicate) {
    setDuplicateInfo(data.duplicate_info);
    setShowDuplicateModal(true);
  } else {
    proceedToReview();
  }
};
```

### Pattern 2: Handle Confirmation Error
```javascript
const handleConfirm = async (force = false) => {
  try {
    await wholesalerBillService.confirmOCRData(data, force);
    showSuccess();
  } catch (error) {
    if (error.response?.status === 409) {
      // Duplicate detected
      setDuplicateInfo(error.response.data.detail);
      setShowDuplicateModal(true);
    }
  }
};
```

### Pattern 3: Modal Callbacks
```javascript
// Upload step - let user proceed or cancel
const handleDuplicateConfirm = () => {
  setShowDuplicateModal(false);
  proceedToReview();  // Continue with review
};

const handleDuplicateCancel = () => {
  setShowDuplicateModal(false);
  resetForm();  // Start over
};

// Confirmation step - retry with force
const handleConfirmWithForce = () => {
  setShowDuplicateModal(false);
  handleConfirm(true);  // Retry with force=true
};
```

## Error Codes

| Status Code | Meaning | Action |
|------------|---------|--------|
| 200 | Success | Proceed normally |
| 400 | Bad Request | Invalid file type or data |
| 409 | Conflict | Duplicate bill detected (when force=false) |
| 500 | Server Error | OCR or database error |

## Database Schema

### WholesalerBill Model
```python
bill_no: String (indexed, used for duplicate detection)
wholesaler_name: String
purchase_date: Date
medicine_id: Integer (foreign key)
quantity_purchased: Integer
total_amount: Float
created_at: DateTime
```

**Note:** Multiple bills can have the same `bill_no` if user chooses to proceed with duplicates.

## Best Practices

1. **Always show warning:** Never silently ignore duplicates
2. **Provide context:** Show details of existing bills
3. **User choice:** Let users decide whether to proceed
4. **Clear messaging:** Explain what "Continue" means
5. **Audit trail:** Consider logging duplicate attempts

## Troubleshooting

### Issue: Duplicate not detected
- Check if `bill_no` is being extracted correctly from OCR
- Verify database connection and query execution
- Check for case sensitivity in bill_no comparison

### Issue: Modal not appearing
- Verify `is_duplicate` flag in API response
- Check modal state management in component
- Ensure modal component is imported and rendered

### Issue: Force parameter not working
- Check query parameter formatting: `?force=true`
- Verify backend receives the parameter
- Check if error handling catches 409 status correctly

## Testing Checklist

- [ ] Upload bill with unique bill number (should proceed)
- [ ] Upload bill with duplicate bill number (should show warning)
- [ ] Click "Continue" on duplicate warning (should proceed)
- [ ] Click "Cancel" on duplicate warning (should reset)
- [ ] Try to save duplicate without force (should get 409 error)
- [ ] Save duplicate with force=true (should succeed)
- [ ] Check database for multiple entries with same bill_no
- [ ] Verify all medicines from duplicate bill are added to inventory
