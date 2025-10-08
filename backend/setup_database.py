"""
Database Auto-Setup Script
Creates database and tables automatically without manual setup
"""
import pymysql
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()

def create_database_if_not_exists():
    """Create the pharmacy database if it doesn't exist"""
    
    # Connect to MySQL server (without specifying database)
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        charset='utf8mb4'
    )
    
    try:
        with connection.cursor() as cursor:
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS pharmacy_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print("✅ Database 'pharmacy_db' created successfully!")
            
        connection.commit()
        
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        return False
        
    finally:
        connection.close()
    
    return True

def create_tables():
    """Create all tables using SQLAlchemy"""
    try:
        # Import all models to register them with Base
        from app.models import Base, User, Medicine, WholesalerBill, ExpiryDatabase, Sale, SalesItem, Prescription, Notification
        from app.database import engine
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✅ All tables created successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        return False

def setup_database():
    """Complete database setup"""
    print("🚀 Starting database setup...")
    
    # Step 1: Create database
    if not create_database_if_not_exists():
        return False
    
    # Step 2: Create tables
    if not create_tables():
        return False
    
    print("🎉 Database setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Copy .env.example to .env")
    print("2. Run: python -m uvicorn app.main:app --reload")
    print("3. Access API at: http://localhost:8000")
    print("4. View docs at: http://localhost:8000/docs")
    
    return True

if __name__ == "__main__":
    setup_database()