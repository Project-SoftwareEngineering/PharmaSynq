"""
Test OCR with Gemini AI on sample wholesaler bill
"""
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.ocr_service import OCRService

# Path to sample bill
sample_bill = "../Sample_Wholesaler_Bill_Apollo.pdf"

if not os.path.exists(sample_bill):
    print(f"❌ Sample bill not found: {sample_bill}")
    print("Looking for bills in project root...")
    # Try alternate path
    sample_bill = "../../Sample_Wholesaler_Bill_Apollo.pdf"
    if not os.path.exists(sample_bill):
        print("❌ Still not found. Please check the file location.")
        exit(1)

print("="*60)
print("Testing OCR with Gemini AI Fallback")
print("="*60)
print(f"\nFile: {os.path.basename(sample_bill)}")
print("\nProcessing...\n")

# Create OCR service
ocr_service = OCRService()

try:
    # Parse the bill
    result = ocr_service.parse_wholesaler_bill(sample_bill)
    
    print("\n" + "="*60)
    print("✓ SUCCESS! Bill processed successfully")
    print("="*60)
    
    print(f"\n📄 Bill Number: {result.bill_no}")
    print(f"🏪 Wholesaler: {result.wholesaler_name}")
    print(f"📅 Purchase Date: {result.purchase_date}")
    print(f"\n💊 Medicines Extracted: {len(result.medicines)}")
    
    print("\n" + "-"*60)
    print("Medicine Details:")
    print("-"*60)
    
    for idx, med in enumerate(result.medicines, 1):
        print(f"\n{idx}. {med.medicine_name}")
        print(f"   Salt: {med.salt_name}")
        print(f"   Batch: {med.batch_no}")
        print(f"   Qty: {med.quantity}")
        print(f"   Price: ₹{med.cost_price_without_tax}")
        print(f"   Expiry: {med.expiry_date}")
        print(f"   Rx Required: {'Yes ✓' if med.is_prescription_required else 'No'}")
    
    print("\n" + "="*60)
    print("✓ All data extracted successfully!")
    print("="*60)
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
