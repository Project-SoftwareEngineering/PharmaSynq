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
    """Create a new medicine"""
    db_medicine = Medicine(**medicine.dict())
    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)
    return db_medicine

@router.get("/", response_model=List[MedicineSchema])
def get_medicines(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get all medicines"""
    medicines = db.query(Medicine).offset(skip).limit(limit).all()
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
    query_filter = db.query(Medicine)
    
    if query:
        query_filter = query_filter.filter(
            or_(
                Medicine.medicine_name.ilike(f"%{query}%"),
                Medicine.salt_name.ilike(f"%{query}%")
            )
        )
    
    if category:
        query_filter = query_filter.filter(Medicine.category.ilike(f"%{category}%"))
    
    if manufacturer:
        query_filter = query_filter.filter(Medicine.manufacturer.ilike(f"%{manufacturer}%"))
    
    if prescription_required is not None:
        query_filter = query_filter.filter(Medicine.is_prescription_required == prescription_required)
    
    if in_stock_only:
        query_filter = query_filter.filter(Medicine.quantity_in_stock > 0)
    
    # Filter out expired medicines
    query_filter = query_filter.filter(Medicine.expiry_date > datetime.now().date())
    
    medicines = query_filter.limit(50).all()
    return medicines

@router.get("/{medicine_id}", response_model=MedicineSchema)
def get_medicine(
    medicine_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get a specific medicine by ID"""
    medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if not medicine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )
    return medicine

@router.put("/{medicine_id}", response_model=MedicineSchema)
def update_medicine(
    medicine_id: int,
    medicine_update: MedicineUpdate,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Update a medicine"""
    medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if not medicine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )
    
    # Update only provided fields
    update_data = medicine_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(medicine, field, value)
    
    medicine.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(medicine)
    return medicine

@router.delete("/{medicine_id}")
def delete_medicine(
    medicine_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Delete a medicine"""
    medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if not medicine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )
    
    db.delete(medicine)
    db.commit()
    return {"message": "Medicine deleted successfully"}

@router.get("/expiring/soon", response_model=List[MedicineSchema])
def get_expiring_medicines(
    days: int = Query(30, description="Number of days to check for expiry"),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get medicines expiring within specified days"""
    cutoff_date = datetime.now().date() + timedelta(days=days)
    
    medicines = db.query(Medicine).filter(
        and_(
            Medicine.expiry_date <= cutoff_date,
            Medicine.expiry_date > datetime.now().date(),
            Medicine.quantity_in_stock > 0
        )
    ).order_by(Medicine.expiry_date).all()
    
    return medicines

@router.get("/stock/low", response_model=List[MedicineSchema])
def get_low_stock_medicines(
    threshold: int = Query(10, description="Stock threshold"),
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get medicines with low stock"""
    medicines = db.query(Medicine).filter(
        and_(
            Medicine.quantity_in_stock <= threshold,
            Medicine.quantity_in_stock > 0
        )
    ).order_by(Medicine.quantity_in_stock).all()
    
    return medicines

@router.get("/categories/list")
def get_categories(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get all unique categories"""
    categories = db.query(Medicine.category).distinct().filter(
        Medicine.category.isnot(None)
    ).all()
    return [cat[0] for cat in categories if cat[0]]

@router.get("/manufacturers/list")
def get_manufacturers(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get all unique manufacturers"""
    manufacturers = db.query(Medicine.manufacturer).distinct().filter(
        Medicine.manufacturer.isnot(None)
    ).all()
    return [mfg[0] for mfg in manufacturers if mfg[0]]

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