from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from datetime import datetime, timedelta
from app.database import get_db
from app.models import Medicine, Sale, Notification, User
from app.schemas import DashboardStats
# from app.utils.auth import get_current_active_user  # Disabled for simple auth

router = APIRouter()

@router.get("/stats", response_model=DashboardStats)
def get_dashboard_stats(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get dashboard statistics"""
    
    # Total medicines
    total_medicines = db.query(Medicine).count()
    
    # Low stock count (threshold: 10)
    low_stock_count = db.query(Medicine).filter(
        and_(
            Medicine.quantity_in_stock <= 10,
            Medicine.quantity_in_stock > 0
        )
    ).count()
    
    # Expiring soon count (next 30 days)
    thirty_days_later = datetime.now().date() + timedelta(days=30)
    expiring_soon_count = db.query(Medicine).filter(
        and_(
            Medicine.expiry_date <= thirty_days_later,
            Medicine.expiry_date > datetime.now().date(),
            Medicine.quantity_in_stock > 0
        )
    ).count()
    
    # Expired count
    expired_count = db.query(Medicine).filter(
        and_(
            Medicine.expiry_date < datetime.now().date(),
            Medicine.quantity_in_stock > 0
        )
    ).count()
    
    # Today's sales
    today = datetime.now().date()
    today_start = datetime.combine(today, datetime.min.time())
    today_end = today_start + timedelta(days=1)
    
    today_sales = db.query(Sale).filter(
        and_(
            Sale.sold_at >= today_start,
            Sale.sold_at < today_end
        )
    ).all()
    
    total_sales_today = len(today_sales)
    revenue_today = sum(sale.total_final_amount for sale in today_sales)
    
    # Unread notifications
    unread_notifications = db.query(Notification).filter(
        Notification.read == False
    ).count()
    
    return DashboardStats(
        total_medicines=total_medicines,
        low_stock_count=low_stock_count,
        expiring_soon_count=expiring_soon_count,
        expired_count=expired_count,
        total_sales_today=total_sales_today,
        revenue_today=revenue_today,
        unread_notifications=unread_notifications
    )

@router.get("/recent-sales")
def get_recent_sales(
    limit: int = 10,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get recent sales"""
    recent_sales = db.query(Sale).order_by(Sale.sold_at.desc()).limit(limit).all()
    
    return [
        {
            "id": sale.id,
            "invoice_no": sale.invoice_no,
            "customer_name": sale.customer_name,
            "total_amount": sale.total_final_amount,
            "sold_at": sale.sold_at,
            "sold_by": sale.sold_by_user.name if sale.sold_by_user else "Unknown"
        }
        for sale in recent_sales
    ]

@router.get("/top-selling-medicines")
def get_top_selling_medicines(
    limit: int = 10,
    days: int = 30,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get top selling medicines in the last N days"""
    cutoff_date = datetime.now() - timedelta(days=days)
    
    # Query to get medicines with total quantity sold
    from app.models import SalesItem
    
    top_medicines = db.query(
        Medicine.medicine_name,
        Medicine.manufacturer,
        func.sum(SalesItem.quantity_sold).label('total_sold'),
        func.sum(SalesItem.subtotal).label('total_revenue')
    ).join(
        SalesItem, Medicine.id == SalesItem.medicine_id
    ).join(
        Sale, SalesItem.sale_id == Sale.id
    ).filter(
        Sale.sold_at >= cutoff_date
    ).group_by(
        Medicine.id, Medicine.medicine_name, Medicine.manufacturer
    ).order_by(
        func.sum(SalesItem.quantity_sold).desc()
    ).limit(limit).all()
    
    return [
        {
            "medicine_name": med.medicine_name,
            "manufacturer": med.manufacturer,
            "total_sold": med.total_sold,
            "total_revenue": float(med.total_revenue)
        }
        for med in top_medicines
    ]

@router.get("/monthly-revenue")
def get_monthly_revenue(
    months: int = 12,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get monthly revenue for the last N months"""
    monthly_data = []
    
    for i in range(months):
        # Calculate month boundaries
        if i == 0:
            month_start = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        else:
            month_start = (datetime.now().replace(day=1) - timedelta(days=1)).replace(day=1)
            for _ in range(i-1):
                month_start = (month_start - timedelta(days=1)).replace(day=1)
        
        # Get next month start
        if month_start.month == 12:
            month_end = month_start.replace(year=month_start.year + 1, month=1)
        else:
            month_end = month_start.replace(month=month_start.month + 1)
        
        # Query sales for this month
        monthly_sales = db.query(Sale).filter(
            and_(
                Sale.sold_at >= month_start,
                Sale.sold_at < month_end
            )
        ).all()
        
        total_revenue = sum(sale.total_final_amount for sale in monthly_sales)
        total_sales = len(monthly_sales)
        
        monthly_data.append({
            "month": month_start.strftime("%Y-%m"),
            "month_name": month_start.strftime("%B %Y"),
            "total_sales": total_sales,
            "total_revenue": total_revenue
        })
    
    return list(reversed(monthly_data))  # Return in chronological order