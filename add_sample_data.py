#!/usr/bin/env python3
"""
Add sample data to the database for testing
"""

import sys
import os
from pathlib import Path
from datetime import datetime, date, timedelta

# Add the backend directory to the path
backend_dir = Path(__file__).parent / "backend"
sys.path.append(str(backend_dir))

from app.database import SessionLocal
from app.models import *

def add_sample_user():
    """Add a sample user for testing"""
    db = SessionLocal()
    try:
        # Create a simple user (without password hashing for simplicity)
        user = User(
            name="Test Pharmacist",
            email="test@pharmasynq.com",
            password_hash="test123",  # In real app, this should be hashed
            role="pharmacist"
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print(f"✅ Created user: {user.name} (ID: {user.id})")
        return user.id
    except Exception as e:
        print(f"❌ Error creating user: {e}")
        db.rollback()
        return None
    finally:
        db.close()

def add_sample_medicines(user_id):
    """Add sample medicines to the database"""
    db = SessionLocal()
    try:
        sample_medicines = [
            {
                "medicine_name": "Crocin 500mg Tab",
                "salt_name": "Paracetamol",
                "batch_no": "PCM2024001",
                "manufacturer": "ABC Pharma",
                "category": "tablet",
                "quantity_in_stock": 100,
                "cost_price_without_tax": 0.50,
                "cost_price_with_tax": 0.59,
                "mrp": 1.00,
                "discount_percentage": 0.0,
                "is_prescription_required": False,
                "expiry_date": date(2026, 10, 31),
                "wholesaler_name": "MedSupply Distributors",
                "purchase_date": date.today(),
                "added_by": user_id
            },
            {
                "medicine_name": "Amoxil 250mg Cap",
                "salt_name": "Amoxicillin",
                "batch_no": "AMX2024002",
                "manufacturer": "XYZ Pharma",
                "category": "capsule",
                "quantity_in_stock": 50,
                "cost_price_without_tax": 2.00,
                "cost_price_with_tax": 2.36,
                "mrp": 4.00,
                "discount_percentage": 0.0,
                "is_prescription_required": True,
                "expiry_date": date(2026, 12, 31),
                "wholesaler_name": "MedSupply Distributors",
                "purchase_date": date.today(),
                "added_by": user_id
            },
            {
                "medicine_name": "Zyrtec 10mg Tab",
                "salt_name": "Cetirizine",
                "batch_no": "CET2024003",
                "manufacturer": "MedCorp",
                "category": "tablet",
                "quantity_in_stock": 75,
                "cost_price_without_tax": 1.20,
                "cost_price_with_tax": 1.42,
                "mrp": 2.40,
                "discount_percentage": 0.0,
                "is_prescription_required": False,
                "expiry_date": date(2026, 11, 30),
                "wholesaler_name": "MedSupply Distributors",
                "purchase_date": date.today(),
                "added_by": user_id
            },
            {
                "medicine_name": "Omez 20mg Cap",
                "salt_name": "Omeprazole",
                "batch_no": "OME2024004",
                "manufacturer": "HealthPharma",
                "category": "capsule",
                "quantity_in_stock": 30,
                "cost_price_without_tax": 3.50,
                "cost_price_with_tax": 4.13,
                "mrp": 7.00,
                "discount_percentage": 0.0,
                "is_prescription_required": True,
                "expiry_date": date(2027, 1, 31),
                "wholesaler_name": "MedSupply Distributors",
                "purchase_date": date.today(),
                "added_by": user_id
            },
            {
                "medicine_name": "Glycomet 500mg Tab",
                "salt_name": "Metformin",
                "batch_no": "MET2024005",
                "manufacturer": "DiaCare",
                "category": "tablet",
                "quantity_in_stock": 60,
                "cost_price_without_tax": 1.80,
                "cost_price_with_tax": 2.12,
                "mrp": 3.60,
                "discount_percentage": 0.0,
                "is_prescription_required": True,
                "expiry_date": date(2027, 3, 31),
                "wholesaler_name": "MedSupply Distributors",
                "purchase_date": date.today(),
                "added_by": user_id
            }
        ]
        
        created_medicines = []
        for med_data in sample_medicines:
            medicine = Medicine(**med_data)
            db.add(medicine)
            db.commit()
            db.refresh(medicine)
            created_medicines.append(medicine)
            print(f"✅ Created medicine: {medicine.medicine_name} (ID: {medicine.id})")
        
        return created_medicines
        
    except Exception as e:
        print(f"❌ Error creating medicines: {e}")
        db.rollback()
        return []
    finally:
        db.close()

def main():
    """Main function to add sample data"""
    print("🏥 Adding Sample Data to PharmaSynq Database")
    print("============================================")
    
    # Add sample user
    user_id = add_sample_user()
    if not user_id:
        print("❌ Failed to create user, aborting...")
        return
    
    # Add sample medicines
    medicines = add_sample_medicines(user_id)
    if not medicines:
        print("❌ Failed to create medicines")
        return
    
    print(f"\n✅ Sample data added successfully!")
    print(f"📊 Created {len(medicines)} medicines")
    print(f"👤 Created 1 test user")
    print(f"\n📋 Test user credentials:")
    print(f"   Email: test@pharmasynq.com")
    print(f"   Password: test123")
    print(f"\n🎯 You can now test the application with clean, structured data!")

if __name__ == "__main__":
    main()