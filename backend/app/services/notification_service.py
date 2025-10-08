from sqlalchemy.orm import Session
from app.models import Notification, Medicine, ExpiryDatabase
from app.schemas import NotificationCreate, NotificationType
from datetime import datetime, timedelta
from typing import List
import logging

logger = logging.getLogger(__name__)

class NotificationService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_notification(self, notification_data: NotificationCreate) -> Notification:
        """Create a new notification"""
        db_notification = Notification(**notification_data.dict())
        self.db.add(db_notification)
        self.db.commit()
        self.db.refresh(db_notification)
        return db_notification
    
    def get_unread_notifications(self, limit: int = 50) -> List[Notification]:
        """Get unread notifications"""
        return self.db.query(Notification).filter(
            Notification.read == False
        ).order_by(Notification.created_at.desc()).limit(limit).all()
    
    def mark_as_read(self, notification_id: int) -> bool:
        """Mark notification as read"""
        notification = self.db.query(Notification).filter(
            Notification.id == notification_id
        ).first()
        if notification:
            notification.read = True
            self.db.commit()
            return True
        return False
    
    def mark_all_as_read(self) -> int:
        """Mark all notifications as read"""
        count = self.db.query(Notification).filter(
            Notification.read == False
        ).update({Notification.read: True})
        self.db.commit()
        return count
    
    def check_expiry_alerts(self, days_ahead: int = 30) -> List[Notification]:
        """Check for medicines expiring within specified days and create notifications"""
        cutoff_date = datetime.now().date() + timedelta(days=days_ahead)
        
        # Find medicines expiring soon
        expiring_medicines = self.db.query(Medicine).filter(
            Medicine.expiry_date <= cutoff_date,
            Medicine.expiry_date > datetime.now().date(),
            Medicine.quantity_in_stock > 0
        ).all()
        
        notifications = []
        for medicine in expiring_medicines:
            # Check if we already have a recent notification for this medicine
            existing_notification = self.db.query(Notification).filter(
                Notification.medicine_id == medicine.id,
                Notification.type == NotificationType.EXPIRY,
                Notification.created_at >= datetime.now() - timedelta(days=7)
            ).first()
            
            if not existing_notification:
                days_to_expiry = (medicine.expiry_date - datetime.now().date()).days
                message = f"Medicine '{medicine.medicine_name}' (Batch: {medicine.batch_no}) will expire in {days_to_expiry} days. {medicine.quantity_in_stock} units remaining."
                
                notification_data = NotificationCreate(
                    type=NotificationType.EXPIRY,
                    message=message,
                    medicine_id=medicine.id
                )
                
                notification = self.create_notification(notification_data)
                notifications.append(notification)
        
        return notifications
    
    def check_low_stock_alerts(self, threshold: int = 10) -> List[Notification]:
        """Check for low stock medicines and create notifications"""
        low_stock_medicines = self.db.query(Medicine).filter(
            Medicine.quantity_in_stock <= threshold,
            Medicine.quantity_in_stock > 0
        ).all()
        
        notifications = []
        for medicine in low_stock_medicines:
            # Check if we already have a recent notification for this medicine
            existing_notification = self.db.query(Notification).filter(
                Notification.medicine_id == medicine.id,
                Notification.type == NotificationType.LOW_STOCK,
                Notification.created_at >= datetime.now() - timedelta(days=1)
            ).first()
            
            if not existing_notification:
                message = f"Low stock alert: '{medicine.medicine_name}' (Batch: {medicine.batch_no}) has only {medicine.quantity_in_stock} units remaining."
                
                notification_data = NotificationCreate(
                    type=NotificationType.LOW_STOCK,
                    message=message,
                    medicine_id=medicine.id
                )
                
                notification = self.create_notification(notification_data)
                notifications.append(notification)
        
        return notifications
    
    def check_expired_medicines(self) -> List[Notification]:
        """Check for expired medicines and create notifications"""
        expired_medicines = self.db.query(Medicine).filter(
            Medicine.expiry_date < datetime.now().date(),
            Medicine.quantity_in_stock > 0
        ).all()
        
        notifications = []
        for medicine in expired_medicines:
            # Check if we already have a recent notification for this medicine
            existing_notification = self.db.query(Notification).filter(
                Notification.medicine_id == medicine.id,
                Notification.type == NotificationType.EXPIRY,
                Notification.created_at >= datetime.now() - timedelta(days=7)
            ).first()
            
            if not existing_notification:
                days_expired = (datetime.now().date() - medicine.expiry_date).days
                message = f"EXPIRED: Medicine '{medicine.medicine_name}' (Batch: {medicine.batch_no}) expired {days_expired} days ago. {medicine.quantity_in_stock} units need to be removed from stock."
                
                notification_data = NotificationCreate(
                    type=NotificationType.EXPIRY,
                    message=message,
                    medicine_id=medicine.id
                )
                
                notification = self.create_notification(notification_data)
                notifications.append(notification)
        
        return notifications
    
    def update_expiry_status(self):
        """Update expiry status in expiry database"""
        today = datetime.now().date()
        thirty_days_later = today + timedelta(days=30)
        
        # Update to expired
        self.db.query(ExpiryDatabase).filter(
            ExpiryDatabase.expiry_date < today
        ).update({ExpiryDatabase.status: "expired"})
        
        # Update to near expiry
        self.db.query(ExpiryDatabase).filter(
            ExpiryDatabase.expiry_date >= today,
            ExpiryDatabase.expiry_date <= thirty_days_later
        ).update({ExpiryDatabase.status: "near_expiry"})
        
        # Update to valid
        self.db.query(ExpiryDatabase).filter(
            ExpiryDatabase.expiry_date > thirty_days_later
        ).update({ExpiryDatabase.status: "valid"})
        
        self.db.commit()
    
    def run_all_checks(self) -> dict:
        """Run all notification checks and return summary"""
        try:
            # Update expiry status first
            self.update_expiry_status()
            
            # Run all checks
            expiry_notifications = self.check_expiry_alerts()
            low_stock_notifications = self.check_low_stock_alerts()
            expired_notifications = self.check_expired_medicines()
            
            total_created = len(expiry_notifications) + len(low_stock_notifications) + len(expired_notifications)
            
            logger.info(f"Notification check completed: {total_created} new notifications created")
            
            return {
                "total_created": total_created,
                "expiry_alerts": len(expiry_notifications),
                "low_stock_alerts": len(low_stock_notifications),
                "expired_alerts": len(expired_notifications)
            }
            
        except Exception as e:
            logger.error(f"Error running notification checks: {str(e)}")
            raise

def get_notification_service(db: Session) -> NotificationService:
    return NotificationService(db)