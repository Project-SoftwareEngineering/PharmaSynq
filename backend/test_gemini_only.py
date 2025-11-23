"""
Test ONLY Gemini AI extraction (bypass OCR completely)
"""
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.ocr_service import OCRService

# Path to sample bill
sample_bill = "../Sample_Wholesaler_Bill_Apollo.pdf"

if not os.path.exists(sample_bill):
    sample_bill = "../../Sample_Wholesaler_Bill_Apollo.pdf"
    if not os.path.exists(sample_bill):
        print("❌ Sample bill not found")
        exit(1)

print("="*60)
print("Testing GEMINI AI ONLY (No OCR)")
print("="*60)
print(f"\nFile: {os.path.basename(sample_bill)}")
print("\nExtracting with Gemini...\n")

# Create OCR service
ocr_service = OCRService()

try:
    # Call Gemini extraction directly
    gemini_result = ocr_service.extract_with_gemini(sample_bill)
    
    if not gemini_result:
        print("❌ Gemini extraction failed")
        exit(1)
    
    print("\n" + "="*60)
    print("✓ Gemini AI Extraction Successful!")
    print("="*60)
    
    print(f"\n📄 Bill Number: {gemini_result.get('bill_no')}")
    print(f"🏪 Wholesaler: {gemini_result.get('wholesaler_name')}")
    print(f"📅 Purchase Date: {gemini_result.get('purchase_date')}")
    print(f"💰 Total Amount: ₹{gemini_result.get('total_amount', 'N/A')}")
    
    medicines = gemini_result.get('medicines', [])
    print(f"\n💊 Medicines Extracted: {len(medicines)}")
    
    print("\n" + "-"*60)
    print("Medicine Details:")
    print("-"*60)
    
    for idx, med in enumerate(medicines, 1):
        print(f"\n{idx}. {med.get('name')}")
        print(f"   Salt: {med.get('salt_composition')}")
        print(f"   Batch: {med.get('batch_no')}")
        print(f"   Mfg: {med.get('mfg_date')}, Exp: {med.get('exp_date')}")
        print(f"   Qty: {med.get('quantity')}")
        print(f"   Price: ₹{med.get('cost_price')}")
        print(f"   MRP: ₹{med.get('mrp', 'N/A')}")
        print(f"   Rx Required: {'Yes ✓' if med.get('rx_required') else 'No'}")
    
    print("\n" + "="*60)
    print("✓ Gemini AI working perfectly!")
    print("="*60)
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
