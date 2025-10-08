"""
Sample data creation script for Pharmacy Management System
Run this after setting up the database to populate with sample data
"""

from sqlalchemy.orm import sessionmaker
from app.database import engine
from app.models import User, Medicine, Notification
# from app.utils.auth import get_password_hash  # Disabled for simple auth
from datetime import datetime, date, timedelta
import random

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_sample_data():
    db = SessionLocal()
    
    try:
        # Create users
        print("Creating sample users...")
        
        # Admin user
        admin_user = db.query(User).filter(User.email == 'admin@pharmacy.com').first()
        if not admin_user:
            admin_user = User(
                name='Admin User',
                email='admin@pharmacy.com',
                password_hash='admin123',  # Simple password for simple auth
                role='admin'
            )
            db.add(admin_user)
        
        # Pharmacist user
        pharmacist_user = db.query(User).filter(User.email == 'pharmacist@pharmacy.com').first()
        if not pharmacist_user:
            pharmacist_user = User(
                name='John Pharmacist',
                email='pharmacist@pharmacy.com',
                password_hash='pharma123',  # Simple password for simple auth
                role='pharmacist'
            )
            db.add(pharmacist_user)
        
        db.commit()
        db.refresh(admin_user)
        db.refresh(pharmacist_user)
        
        # Create sample medicines
        print("Creating sample medicines...")
        
        sample_medicines = [
            {
                'medicine_name': 'Paracetamol 500mg',
                'salt_name': 'Paracetamol',
                'batch_no': 'PCM001',
                'manufacturer': 'ABC Pharma',
                'category': 'Tablet',
                'quantity_in_stock': 150,
                'cost_price_without_tax': 0.50,
                'cost_price_with_tax': 0.59,
                'mrp': 1.00,
                'discount_percentage': 0.0,
                'is_prescription_required': False,
                'expiry_date': date.today() + timedelta(days=365),
                'wholesaler_name': 'MedSupply Co.',
                'purchase_date': date.today() - timedelta(days=30),
                'added_by': pharmacist_user.id
            },
            {
                'medicine_name': 'Amoxicillin 250mg',
                'salt_name': 'Amoxicillin',
                'batch_no': 'AMX001',
                'manufacturer': 'XYZ Pharmaceuticals',
                'category': 'Capsule',
                'quantity_in_stock': 75,
                'cost_price_without_tax': 2.50,
                'cost_price_with_tax': 2.95,
                'mrp': 5.00,
                'discount_percentage': 10.0,
                'is_prescription_required': True,
                'expiry_date': date.today() + timedelta(days=500),
                'wholesaler_name': 'MedSupply Co.',
                'purchase_date': date.today() - timedelta(days=20),
                'added_by': pharmacist_user.id
            },
            {
                'medicine_name': 'Cough Syrup',
                'salt_name': 'Dextromethorphan',
                'batch_no': 'CS001',
                'manufacturer': 'Remedy Labs',
                'category': 'Syrup',
                'quantity_in_stock': 25,
                'cost_price_without_tax': 15.00,
                'cost_price_with_tax': 17.70,
                'mrp': 30.00,
                'discount_percentage': 5.0,
                'is_prescription_required': False,
                'expiry_date': date.today() + timedelta(days=180),
                'wholesaler_name': 'HealthCare Distributors',
                'purchase_date': date.today() - timedelta(days=15),
                'added_by': pharmacist_user.id
            },
            {
                'medicine_name': 'Insulin Injection',
                'salt_name': 'Human Insulin',
                'batch_no': 'INS001',
                'manufacturer': 'DiabetesCare Inc.',
                'category': 'Injection',
                'quantity_in_stock': 8,
                'cost_price_without_tax': 45.00,
                'cost_price_with_tax': 53.10,
                'mrp': 80.00,
                'discount_percentage': 0.0,
                'is_prescription_required': True,
                'expiry_date': date.today() + timedelta(days=90),
                'wholesaler_name': 'SpecialtyMeds Ltd.',
                'purchase_date': date.today() - timedelta(days=10),
                'added_by': pharmacist_user.id
            },
            {
                'medicine_name': 'Vitamin D3 Tablets',
                'salt_name': 'Cholecalciferol',
                'batch_no': 'VD3001',
                'manufacturer': 'NutriPharma',
                'category': 'Tablet',
                'quantity_in_stock': 200,
                'cost_price_without_tax': 1.20,
                'cost_price_with_tax': 1.42,
                'mrp': 2.50,
                'discount_percentage': 15.0,
                'is_prescription_required': False,
                'expiry_date': date.today() + timedelta(days=720),
                'wholesaler_name': 'Wellness Distributors',
                'purchase_date': date.today() - timedelta(days=5),
                'added_by': pharmacist_user.id
            },
            {
                'medicine_name': 'Expired Medicine Sample',
                'salt_name': 'Test Salt',
                'batch_no': 'EXP001',
                'manufacturer': 'Test Pharma',
                'category': 'Tablet',
                'quantity_in_stock': 50,
                'cost_price_without_tax': 1.00,
                'cost_price_with_tax': 1.18,
                'mrp': 2.00,
                'discount_percentage': 0.0,
                'is_prescription_required': False,
                'expiry_date': date.today() - timedelta(days=30),  # Expired
                'wholesaler_name': 'Test Distributors',
                'purchase_date': date.today() - timedelta(days=400),
                'added_by': pharmacist_user.id
            }
        ]
        
        for medicine_data in sample_medicines:
            existing_medicine = db.query(Medicine).filter(
                Medicine.medicine_name == medicine_data['medicine_name'],
                Medicine.batch_no == medicine_data['batch_no']
            ).first()
            
            if not existing_medicine:
                medicine = Medicine(**medicine_data)
                db.add(medicine)
        
        db.commit()
        
        # Create sample notifications
        print("Creating sample notifications...")
        
        sample_notifications = [
            {
                'type': 'low_stock',
                'message': 'Low stock alert: Insulin Injection (Batch: INS001) has only 8 units remaining.',
                'created_at': datetime.now() - timedelta(hours=2),
                'read': False
            },
            {
                'type': 'expiry',
                'message': 'Medicine Cough Syrup (Batch: CS001) will expire in 180 days. 25 units remaining.',
                'created_at': datetime.now() - timedelta(hours=6),
                'read': False
            },
            {
                'type': 'expiry',
                'message': 'EXPIRED: Medicine Expired Medicine Sample (Batch: EXP001) expired 30 days ago. 50 units need to be removed from stock.',
                'created_at': datetime.now() - timedelta(days=1),
                'read': True
            }
        ]
        
        for notification_data in sample_notifications:
            notification = Notification(**notification_data)
            db.add(notification)
        
        db.commit()
        
        print("✅ Sample data created successfully!")
        print("\n📊 Summary:")
        print(f"   Users: {db.query(User).count()}")
        print(f"   Medicines: {db.query(Medicine).count()}")
        print(f"   Notifications: {db.query(Notification).count()}")
        print("\n🔐 Login credentials:")
        print("   Admin: admin@pharmacy.com / admin123")
        print("   Pharmacist: pharmacist@pharmacy.com / pharma123")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {str(e)}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()