from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, func
from typing import Optional, List
from datetime import datetime, timedelta
from app.database import get_db
from app.models import Medicine, User
from app.schemas import (
    Medicine as MedicineSchema, 
    MedicineCreate, 
    MedicineUpdate, 
    MedicineSearch,
    MedicineSearchQuery
)
# from app.utils.auth import get_current_active_user  # Disabled for simple auth

router = APIRouter()

@router.post("/", response_model=MedicineSchema)
def create_medicine(
    medicine: MedicineCreate, 
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Create new medicine"""
    db_medicine = Medicine(**medicine.dict())
    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)
    return db_medicine

@router.get("/", response_model=List[MedicineSchema])
def get_medicines(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get all medicines"""
    medicines = db.query(Medicine).all()
    return medicines

@router.get("/search", response_model=List[MedicineSchema])
def search_medicines(
    query: Optional[str] = Query(None, description="Search query for medicine name or salt name"),
    category: Optional[str] = Query(None, description="Filter by category"),
    manufacturer: Optional[str] = Query(None, description="Filter by manufacturer"),
    prescription_required: Optional[bool] = Query(None, description="Filter by prescription requirement"),
    in_stock_only: bool = Query(True, description="Show only medicines in stock"),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Search medicines with filters"""
    
    # Start with base query
    medicines_query = db.query(Medicine)
    
    # Apply filters
    if query:
        medicines_query = medicines_query.filter(
            or_(
                Medicine.medicine_name.ilike(f"%{query}%"),
                Medicine.salt_name.ilike(f"%{query}%")
            )
        )
    
    if category:
        medicines_query = medicines_query.filter(Medicine.category.ilike(f"%{category}%"))
    
    if manufacturer:
        medicines_query = medicines_query.filter(Medicine.manufacturer.ilike(f"%{manufacturer}%"))
    
    if prescription_required is not None:
        medicines_query = medicines_query.filter(Medicine.is_prescription_required == prescription_required)
    
    if in_stock_only:
        medicines_query = medicines_query.filter(Medicine.quantity_in_stock > 0)
    
    medicines = medicines_query.all()
    return medicines

@router.get("/{medicine_id}", response_model=MedicineSchema)
def get_medicine(
    medicine_id: int, 
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get medicine by ID"""
    medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")
    return medicine

@router.put("/{medicine_id}", response_model=MedicineSchema)
def update_medicine(
    medicine_id: int,
    medicine_update: MedicineUpdate,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Update medicine"""
    medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")
    
    # Update fields
    for field, value in medicine_update.dict(exclude_unset=True).items():
        setattr(medicine, field, value)
    
    db.commit()
    db.refresh(medicine)
    return medicine

@router.delete("/{medicine_id}")
def delete_medicine(
    medicine_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Delete medicine"""
    medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")
    
    db.delete(medicine)
    db.commit()
    return {"message": "Medicine deleted successfully"}

@router.get("/low-stock/alert", response_model=List[MedicineSchema])
def get_low_stock_medicines(
    threshold: int = Query(10, description="Stock threshold for low stock alert"),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get medicines with low stock"""
    medicines = db.query(Medicine).filter(
        and_(
            Medicine.quantity_in_stock <= threshold,
            Medicine.quantity_in_stock > 0
        )
    ).all()
    return medicines

@router.get("/expiring/alert", response_model=List[MedicineSchema])
def get_expiring_medicines(
    days: int = Query(30, description="Number of days to check for expiring medicines"),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get medicines expiring within specified days"""
    target_date = datetime.now().date() + timedelta(days=days)
    medicines = db.query(Medicine).filter(
        Medicine.expiry_date <= target_date
    ).all()
    return medicines

@router.get("/stats/summary")
def get_medicine_stats(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get medicine statistics summary"""
    total_medicines = db.query(Medicine).count()
    total_stock = db.query(func.sum(Medicine.quantity_in_stock)).scalar() or 0
    low_stock_count = db.query(Medicine).filter(Medicine.quantity_in_stock <= 10).count()
    out_of_stock_count = db.query(Medicine).filter(Medicine.quantity_in_stock == 0).count()
    
    return {
        "total_medicines": total_medicines,
        "total_stock": total_stock,
        "low_stock_count": low_stock_count,
        "out_of_stock_count": out_of_stock_count
    }