from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile
from sqlalchemy.orm import Session, joinedload
from typing import List
from datetime import datetime, timedelta
import os
import uuid
import logging
from app.database import get_db
from app.models import Medicine, Sale, SalesItem, Prescription, User, Notification
from app.schemas import (
    Sale as SaleSchema,
    SaleCreate,
    SalesItem as SalesItemSchema,
    NotificationCreate,
    NotificationType
)
# from app.utils.auth import get_current_active_user  # Disabled for simple auth
from app.services.pdf_service import pdf_generator
from app.services.notification_service import get_notification_service

router = APIRouter()
logger = logging.getLogger(__name__)

def generate_invoice_number() -> str:
    """Generate unique invoice number"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_suffix = str(uuid.uuid4())[:6].upper()
    return f"INV-{timestamp}-{random_suffix}"

@router.post("/", response_model=SaleSchema)
def create_sale(
    sale_data: SaleCreate,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Create a new sale"""
    # Validate items and check stock
    total_before_tax = 0.0
    total_tax = 0.0
    validated_items = []
    
    for item in sale_data.items:
        # Get medicine
        medicine = db.query(Medicine).filter(Medicine.id == item.medicine_id).first()
        if not medicine:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Medicine with ID {item.medicine_id} not found"
            )
        
        # Check stock availability
        if medicine.quantity_in_stock < item.quantity_sold:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock for {medicine.medicine_name}. Available: {medicine.quantity_in_stock}, Requested: {item.quantity_sold}"
            )
        
        # Check expiry
        if medicine.expiry_date <= datetime.now().date():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Medicine {medicine.medicine_name} is expired"
            )
        
        # Check prescription requirement
        if medicine.is_prescription_required and not sale_data.prescription_uploaded:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Prescription required for {medicine.medicine_name}"
            )
        
        # Calculate item totals - MRP is final price, calculate base amount
        mrp_per_unit = item.selling_price_per_unit  # This is MRP (final price)
        total_mrp = mrp_per_unit * item.quantity_sold
        
        # Apply discount on MRP first
        discount_amount = total_mrp * (item.discount_percentage / 100)
        mrp_after_discount = total_mrp - discount_amount
        
        # Calculate base amount from discounted MRP (Base = MRP ÷ 1.05)
        base_amount = mrp_after_discount / 1.05
        
        # Tax is 5% of base amount
        tax_amount = base_amount * 0.05
        item_total = base_amount + tax_amount  # Should equal mrp_after_discount
        
        total_before_tax += base_amount
        total_tax += tax_amount
        
        validated_items.append({
            'item': item,
            'medicine': medicine,
            'subtotal': item_total
        })
    
    # Calculate totals
    total_after_tax = total_before_tax + total_tax
    total_final_amount = total_after_tax - sale_data.discount_applied
    
    # Create sale record
    invoice_no = generate_invoice_number()
    db_sale = Sale(
        invoice_no=invoice_no,
        customer_name=sale_data.customer_name,
        customer_phone=sale_data.customer_phone,
        prescription_uploaded=sale_data.prescription_uploaded,
        total_before_tax=total_before_tax,
        total_after_tax=total_after_tax,
        discount_applied=sale_data.discount_applied,
        total_final_amount=total_final_amount,
        sold_by=1  # Default user ID for simple auth
    )
    
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    
    # Create sale items and update stock
    for validated_item in validated_items:
        item_data = validated_item['item']
        medicine = validated_item['medicine']
        subtotal = validated_item['subtotal']
        
        # Create sales item
        db_item = SalesItem(
            sale_id=db_sale.id,
            medicine_id=item_data.medicine_id,
            batch_no=item_data.batch_no,
            quantity_sold=item_data.quantity_sold,
            selling_price_per_unit=item_data.selling_price_per_unit,
            subtotal=subtotal,
            tax_percentage=item_data.tax_percentage,
            discount_percentage=item_data.discount_percentage
        )
        db.add(db_item)
        
        # Update medicine stock
        medicine.quantity_in_stock -= item_data.quantity_sold
        
        # Safety check: ensure stock doesn't go negative (race condition protection)
        if medicine.quantity_in_stock < 0:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Stock became negative for {medicine.medicine_name}. Possible race condition. Please try again."
            )
        
        # Check if THIS SPECIFIC MEDICINE is now low on stock and trigger notification immediately
        if medicine.quantity_in_stock <= 10:
            notification_service = get_notification_service(db)
            # Check for low stock for this specific medicine
            existing_notification = db.query(Notification).filter(
                Notification.medicine_id == medicine.id,
                Notification.type == 'low_stock',
                Notification.created_at >= datetime.now() - timedelta(hours=24)  # Within last 24 hours
            ).first()
            
            # Only create notification if no recent one exists
            if not existing_notification:
                message = f"Low stock alert: '{medicine.medicine_name}' (Batch: {medicine.batch_no}) has only {medicine.quantity_in_stock} units remaining after recent sale."
                notification_data = NotificationCreate(
                    type=NotificationType.LOW_STOCK,
                    message=message,
                    medicine_id=medicine.id
                )
                notification_service.create_notification(notification_data)
                logger.info(f"Low stock notification created for medicine ID {medicine.id}")
    
    db.commit()
    
    # Generate PDF bill
    try:
        pdf_filename = f"bill_{invoice_no}.pdf"
        pdf_path = os.path.join("generated_bills", pdf_filename)
        os.makedirs("generated_bills", exist_ok=True)
        
        # Query sale with all relationships for PDF generation
        sale_with_relations = db.query(Sale).options(
            joinedload(Sale.sales_items).joinedload(SalesItem.medicine),
            joinedload(Sale.sold_by_user)
        ).filter(Sale.id == db_sale.id).first()
        
        if sale_with_relations:
            pdf_generator.generate_bill(sale_with_relations, pdf_path)
            db_sale.pdf_path = pdf_path
            db.commit()
        
    except Exception as e:
        # Don't fail the sale if PDF generation fails
        print(f"PDF generation failed: {str(e)}")
        import traceback
        traceback.print_exc()
    
    return db_sale

@router.get("/", response_model=List[SaleSchema])
def get_sales(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get all sales"""
    sales = db.query(Sale).order_by(Sale.sold_at.desc()).offset(skip).limit(limit).all()
    return sales

@router.get("/{sale_id}", response_model=SaleSchema)
def get_sale(
    sale_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get a specific sale by ID"""
    sale = db.query(Sale).filter(Sale.id == sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )
    return sale

@router.post("/{sale_id}/prescription")
def upload_prescription(
    sale_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Upload prescription for a sale"""
    # Validate file type
    allowed_extensions = {'pdf', 'jpg', 'jpeg', 'png'}
    file_extension = file.filename.split('.')[-1].lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Allowed: PDF, JPG, JPEG, PNG"
        )
    
    # Check if sale exists
    sale = db.query(Sale).filter(Sale.id == sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )
    
    # Save file
    os.makedirs("uploads/prescriptions", exist_ok=True)
    filename = f"prescription_{sale_id}_{uuid.uuid4().hex}.{file_extension}"
    file_path = os.path.join("uploads/prescriptions", filename)
    
    try:
        with open(file_path, "wb") as buffer:
            buffer.write(file.file.read())
        
        # Create prescription record
        prescription = Prescription(
            sale_id=sale_id,
            file_path=file_path
        )
        db.add(prescription)
        
        # Update sale
        sale.prescription_uploaded = True
        db.commit()
        
        return {"message": "Prescription uploaded successfully", "file_path": file_path}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"File upload failed: {str(e)}"
        )

@router.get("/today/stats")
def get_today_sales_stats(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get today's sales statistics"""
    today = datetime.now().date()
    
    # Get today's sales
    today_sales = db.query(Sale).filter(
        Sale.sold_at >= datetime.combine(today, datetime.min.time()),
        Sale.sold_at < datetime.combine(today, datetime.min.time()) + timedelta(days=1)
    ).all()
    
    total_sales = len(today_sales)
    total_revenue = sum(sale.total_final_amount for sale in today_sales)
    
    return {
        "date": today,
        "total_sales": total_sales,
        "total_revenue": total_revenue,
        "average_sale_value": total_revenue / total_sales if total_sales > 0 else 0
    }

@router.get("/{sale_id}/download-bill")
def download_bill(
    sale_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Download PDF bill for a sale"""
    from fastapi.responses import FileResponse
    
    # Get sale
    sale = db.query(Sale).filter(Sale.id == sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )
    
    # Check if PDF exists
    if not sale.pdf_path or not os.path.exists(sale.pdf_path):
        # Regenerate PDF if missing
        try:
            pdf_filename = f"bill_{sale.invoice_no}.pdf"
            pdf_path = os.path.join("generated_bills", pdf_filename)
            os.makedirs("generated_bills", exist_ok=True)
            
            # Query sale with all relationships for PDF generation
            sale_with_relations = db.query(Sale).options(
                joinedload(Sale.sales_items).joinedload(SalesItem.medicine),
                joinedload(Sale.sold_by_user)
            ).filter(Sale.id == sale.id).first()
            
            if sale_with_relations:
                pdf_generator.generate_bill(sale_with_relations, pdf_path)
                sale.pdf_path = pdf_path
                db.commit()
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to generate PDF: {str(e)}"
            )
    
    return FileResponse(
        path=sale.pdf_path,
        filename=f"bill_{sale.invoice_no}.pdf",
        media_type='application/pdf'
    )