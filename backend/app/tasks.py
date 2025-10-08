from app.celery_app import celery_app
from app.database import SessionLocal
from app.services.notification_service import NotificationService
import logging

logger = logging.getLogger(__name__)

@celery_app.task
def check_expiry_notifications():
    """Celery task to check for expiry notifications"""
    try:
        db = SessionLocal()
        notification_service = NotificationService(db)
        
        result = notification_service.check_expiry_alerts(days_ahead=30)
        
        db.close()
        
        logger.info(f"Expiry check completed: {len(result)} notifications created")
        return {"status": "success", "notifications_created": len(result)}
        
    except Exception as e:
        logger.error(f"Error in expiry notification task: {str(e)}")
        return {"status": "error", "message": str(e)}

@celery_app.task
def check_low_stock_notifications():
    """Celery task to check for low stock notifications"""
    try:
        db = SessionLocal()
        notification_service = NotificationService(db)
        
        result = notification_service.check_low_stock_alerts(threshold=10)
        
        db.close()
        
        logger.info(f"Low stock check completed: {len(result)} notifications created")
        return {"status": "success", "notifications_created": len(result)}
        
    except Exception as e:
        logger.error(f"Error in low stock notification task: {str(e)}")
        return {"status": "error", "message": str(e)}

@celery_app.task
def update_expiry_status():
    """Celery task to update expiry status"""
    try:
        db = SessionLocal()
        notification_service = NotificationService(db)
        
        notification_service.update_expiry_status()
        
        db.close()
        
        logger.info("Expiry status update completed")
        return {"status": "success", "message": "Expiry status updated"}
        
    except Exception as e:
        logger.error(f"Error in expiry status update task: {str(e)}")
        return {"status": "error", "message": str(e)}

@celery_app.task
def send_email_notification(to_email: str, subject: str, message: str):
    """Celery task to send email notifications"""
    try:
        # This would integrate with your email service
        # For now, just log the email
        logger.info(f"Email notification: To={to_email}, Subject={subject}, Message={message}")
        return {"status": "success", "message": "Email sent"}
        
    except Exception as e:
        logger.error(f"Error sending email: {str(e)}")
        return {"status": "error", "message": str(e)}