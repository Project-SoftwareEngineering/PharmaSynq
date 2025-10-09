from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile
from sqlalchemy.orm import Session
from typing import List
import os
import uuid
from datetime import datetime
from app.database import get_db
from app.models import WholesalerBill, Medicine, User
from app.schemas import (
    WholesalerBill as WholesalerBillSchema,
    WholesalerBillCreate,
    OCRExtractedData,
    MedicineCreate
)
# from app.utils.auth import get_current_active_user  # Disabled for simple auth
from app.services.ocr_service import ocr_service

router = APIRouter()

@router.post("/upload-ocr", response_model=OCRExtractedData)
def upload_bill_for_ocr(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Upload wholesaler bill and extract data using OCR"""
    # Validate file type
    allowed_extensions = {'pdf', 'jpg', 'jpeg', 'png'}
    file_extension = file.filename.split('.')[-1].lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Allowed: PDF, JPG, JPEG, PNG"
        )
    
    # Save uploaded file
    os.makedirs("uploads/bills", exist_ok=True)
    filename = f"bill_{uuid.uuid4().hex}.{file_extension}"
    file_path = os.path.join("uploads/bills", filename)
    
    try:
        with open(file_path, "wb") as buffer:
            buffer.write(file.file.read())
        
        # Extract data using OCR
        extracted_data = ocr_service.parse_wholesaler_bill(file_path)
        
        # Note: File path is stored separately and will be used during confirmation
        # The extracted_data only contains the OCR results as per schema
        
        return extracted_data
        
    except Exception as e:
        # Clean up file if OCR fails
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"OCR extraction failed: {str(e)}"
        )

@router.post("/confirm-ocr")
def confirm_ocr_data(
    extracted_data: OCRExtractedData,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Confirm and save OCR extracted data to database"""
    try:
        created_medicines = []
        created_bills = []
        
        for medicine_data in extracted_data.medicines:
            # Check if medicine with same batch already exists
            existing_medicine = db.query(Medicine).filter(
                Medicine.medicine_name == medicine_data.medicine_name,
                Medicine.batch_no == medicine_data.batch_no
            ).first()
            
            if existing_medicine:
                # Update existing medicine stock and missing fields
                existing_medicine.quantity_in_stock += medicine_data.quantity
                if not existing_medicine.salt_name and medicine_data.salt_name:
                    existing_medicine.salt_name = medicine_data.salt_name
                # Update prescription requirement
                existing_medicine.is_prescription_required = medicine_data.is_prescription_required
                existing_medicine.updated_at = datetime.utcnow()
                created_medicines.append(existing_medicine)
            else:
                # Create new medicine
                new_medicine = Medicine(
                    medicine_name=medicine_data.medicine_name,
                    salt_name=medicine_data.salt_name,
                    batch_no=medicine_data.batch_no,
                    manufacturer=medicine_data.manufacturer,
                    quantity_in_stock=medicine_data.quantity,
                    cost_price_without_tax=medicine_data.cost_price_without_tax,
                    cost_price_with_tax=medicine_data.cost_price_with_tax,
                    mrp=medicine_data.mrp,
                    expiry_date=medicine_data.expiry_date,
                    is_prescription_required=medicine_data.is_prescription_required,
                    wholesaler_name=medicine_data.wholesaler_name or extracted_data.wholesaler_name,
                    purchase_date=extracted_data.purchase_date or datetime.now().date(),
                    added_by=1  # Default user ID for simple auth
                )
                
                db.add(new_medicine)
                db.commit()
                db.refresh(new_medicine)
                created_medicines.append(new_medicine)
            
            # Create wholesaler bill record
            bill_record = WholesalerBill(
                bill_no=extracted_data.bill_no or f"BILL-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                wholesaler_name=medicine_data.wholesaler_name or extracted_data.wholesaler_name or "Unknown",
                purchase_date=extracted_data.purchase_date or datetime.now().date(),
                medicine_id=new_medicine.id if not existing_medicine else existing_medicine.id,
                quantity_purchased=medicine_data.quantity,
                total_amount=medicine_data.cost_price_with_tax * medicine_data.quantity,
                uploaded_bill_image=None  # File path will be handled separately if needed
            )
            
            db.add(bill_record)
            created_bills.append(bill_record)
        
        db.commit()
        
        return {
            "message": "OCR data confirmed and saved successfully",
            "medicines_created": len([m for m in created_medicines if not db.query(Medicine).filter(Medicine.id == m.id).first()]),
            "medicines_updated": len([m for m in created_medicines if db.query(Medicine).filter(Medicine.id == m.id).first()]),
            "bills_created": len(created_bills)
        }
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save OCR data: {str(e)}"
        )

@router.post("/", response_model=WholesalerBillSchema)
def create_wholesaler_bill(
    bill: WholesalerBillCreate,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Create a wholesaler bill manually"""
    db_bill = WholesalerBill(**bill.dict())
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return db_bill

@router.get("/", response_model=List[WholesalerBillSchema])
def get_wholesaler_bills(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get all wholesaler bills"""
    bills = db.query(WholesalerBill).order_by(WholesalerBill.created_at.desc()).offset(skip).limit(limit).all()
    return bills

@router.get("/{bill_id}", response_model=WholesalerBillSchema)
def get_wholesaler_bill(
    bill_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get a specific wholesaler bill by ID"""
    bill = db.query(WholesalerBill).filter(WholesalerBill.id == bill_id).first()
    if not bill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wholesaler bill not found"
        )
    return bill

@router.delete("/{bill_id}")
def delete_wholesaler_bill(
    bill_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Delete a wholesaler bill"""
    bill = db.query(WholesalerBill).filter(WholesalerBill.id == bill_id).first()
    if not bill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wholesaler bill not found"
        )
    
    # Delete associated file if exists
    if bill.uploaded_bill_image and os.path.exists(bill.uploaded_bill_image):
        try:
            os.remove(bill.uploaded_bill_image)
        except:
            pass  # Continue even if file deletion fails
    
    db.delete(bill)
    db.commit()
    return {"message": "Wholesaler bill deleted successfully"}