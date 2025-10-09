# Wholesaler Bill Format Requirements for PharmaSynq

## 📋 **Expected Bill Format**

Your PharmaSynq system expects wholesaler bills in the following format for optimal OCR processing:

### **1. Header Information**
- **Wholesaler Name**: Company name of the supplier
- **Address**: Complete address with PIN code
- **Contact Details**: Phone, email
- **GST Number**: For tax compliance
- **Invoice Number**: Unique bill identifier
- **Date**: Invoice date
- **Due Date**: Payment due date

### **2. Customer Information (Bill To)**
- **Pharmacy Name**: Your pharmacy name
- **Address**: Your pharmacy address
- **Contact Details**: Phone number

### **3. Medicine Details Table**
The system expects a table with the following columns:

| Field | Description | Example |
|-------|-------------|---------|
| **S.No** | Serial number | 1, 2, 3... |
| **Medicine Name** | Brand/Trade name with strength | Crocin 500mg Tab |
| **Salt Name** | Generic/Active ingredient | Paracetamol |
| **Batch No** | Manufacturing batch number | PCM2024001 |
| **Manufacturer** | Medicine manufacturer | ABC Pharma |
| **Quantity** | Number of units purchased | 100 |
| **Expiry Date** | Expiry date | Oct-2026 |
| **Rate** | Per unit cost price | ₹0.50 |
| **Amount** | Total amount (Qty × Rate) | ₹50.00 |

### **4. Financial Summary**
- **Sub Total**: Total before taxes
- **CGST**: Central GST (usually 9%)
- **SGST**: State GST (usually 9%) 
- **Total Amount**: Final amount payable

### **5. Additional Information**
- **Terms & Conditions**
- **Payment terms**
- **Return policy**
- **Authorized signature**

## 🎯 **OCR-Friendly Format Tips**

### **Font Requirements:**
- Use **clear, readable fonts** (Arial, Helvetica)
- **Minimum font size**: 10pt
- **Avoid decorative fonts**

### **Layout Guidelines:**
- **Tables should have clear borders**
- **Proper spacing between rows**
- **Consistent alignment**
- **No overlapping text**

### **Quality Requirements:**
- **High resolution PDF** (300 DPI minimum)
- **Good contrast** (dark text on light background)
- **No skewed or tilted text**
- **Clear scan quality**

## 📁 **Supported File Formats**

Your PharmaSynq system accepts:
- **PDF files** (.pdf) - Recommended
- **JPEG images** (.jpg, .jpeg)
- **PNG images** (.png)

## 🔍 **Sample Data Extraction**

From the sample bill, the system will extract:

```json
{
  "wholesaler_name": "MedSupply Distributors Pvt. Ltd.",
  "bill_no": "INV-2025-001234",
  "purchase_date": "2025-10-08",
  "medicines": [
    {
      "medicine_name": "Crocin 500mg Tab",
      "salt_name": "Paracetamol",
      "batch_no": "PCM2024001",
      "manufacturer": "ABC Pharma",
      "quantity": 100,
      "cost_price_without_tax": 0.50,
      "cost_price_with_tax": 0.59,
      "mrp": 1.00,
      "expiry_date": "2026-10-31"
    }
  ]
}
```

## ⚡ **Quick Upload Process**

1. **Navigate to "Add Bill"** in PharmaSynq
2. **Upload your wholesaler bill** (PDF/Image)
3. **Wait for OCR processing**
4. **Review extracted data**
5. **Confirm and save** to inventory

## 🚨 **Common Issues to Avoid**

- ❌ **Blurry or low-quality scans**
- ❌ **Handwritten bills** (OCR works best with printed text)
- ❌ **Missing essential information** (batch numbers, expiry dates)
- ❌ **Unclear table structures**
- ❌ **Multiple bills in one file**

## 🎉 **Best Practices**

- ✅ **Use the sample format** as a reference
- ✅ **Ensure all fields are clearly visible**
- ✅ **Double-check extracted data** before confirming
- ✅ **Keep original bills** for reference
- ✅ **Regular system updates** for better OCR accuracy

---

**The generated `Sample_Wholesaler_Bill.pdf` follows all these guidelines and can be used as a template for your suppliers or for testing the OCR functionality.**