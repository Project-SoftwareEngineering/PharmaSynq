from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Notification, User
from app.schemas import Notification as NotificationSchema
# from app.utils.auth import get_current_active_user  # Disabled for simple auth
from app.services.notification_service import get_notification_service

router = APIRouter()

@router.get("/", response_model=List[NotificationSchema])
def get_notifications(
    unread_only: bool = False,
    limit: int = 50,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get notifications"""
    query = db.query(Notification)
    
    if unread_only:
        query = query.filter(Notification.read == False)
    
    notifications = query.order_by(Notification.created_at.desc()).limit(limit).all()
    return notifications

@router.put("/{notification_id}/read")
def mark_notification_as_read(
    notification_id: int,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Mark a notification as read"""
    notification_service = get_notification_service(db)
    success = notification_service.mark_as_read(notification_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found"
        )
    
    return {"message": "Notification marked as read"}

@router.put("/read-all")
def mark_all_notifications_as_read(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Mark all notifications as read"""
    notification_service = get_notification_service(db)
    count = notification_service.mark_all_as_read()
    
    return {"message": f"{count} notifications marked as read"}

@router.post("/check-expiries")
def check_expiry_notifications(
    days_ahead: int = 30,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Manually trigger expiry notifications check"""
    notification_service = get_notification_service(db)
    notifications = notification_service.check_expiry_alerts(days_ahead=days_ahead)
    
    return {
        "message": f"Expiry check completed",
        "notifications_created": len(notifications)
    }

@router.post("/check-low-stock")
def check_low_stock_notifications(
    threshold: int = 10,
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Manually trigger low stock notifications check"""
    notification_service = get_notification_service(db)
    notifications = notification_service.check_low_stock_alerts(threshold=threshold)
    
    return {
        "message": f"Low stock check completed",
        "notifications_created": len(notifications)
    }

@router.post("/run-all-checks")
def run_all_notification_checks(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Run all notification checks"""
    notification_service = get_notification_service(db)
    result = notification_service.run_all_checks()
    
    return {
        "message": "All notification checks completed",
        **result
    }

@router.get("/stats")
def get_notification_stats(
    db: Session = Depends(get_db)
    # current_user: User = Depends(get_current_active_user)  # Disabled for simple auth
):
    """Get notification statistics"""
    total_notifications = db.query(Notification).count()
    unread_notifications = db.query(Notification).filter(Notification.read == False).count()
    expiry_notifications = db.query(Notification).filter(Notification.type == "expiry").count()
    low_stock_notifications = db.query(Notification).filter(Notification.type == "low_stock").count()
    
    return {
        "total_notifications": total_notifications,
        "unread_notifications": unread_notifications,
        "expiry_notifications": expiry_notifications,
        "low_stock_notifications": low_stock_notifications
    }