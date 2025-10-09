#!/usr/bin/env python3
"""
Database Reset Script for Pharmacy Management System
This script will drop all existing tables and recreate them with fresh schema
"""

import sys
import os
from pathlib import Path

# Add the backend directory to the path so we can import our modules
backend_dir = Path(__file__).parent / "backend"
sys.path.append(str(backend_dir))

from app.database import engine, Base
from app.models import *
from sqlalchemy import text
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def reset_database():
    """
    Drop all tables and recreate them
    """
    try:
        logger.info("Starting database reset...")
        
        # Drop all tables
        logger.info("Dropping all existing tables...")
        Base.metadata.drop_all(bind=engine)
        logger.info("All tables dropped successfully!")
        
        # Recreate all tables
        logger.info("Creating fresh tables...")
        Base.metadata.create_all(bind=engine)
        logger.info("All tables created successfully!")
        
        # Verify tables were created
        with engine.connect() as connection:
            result = connection.execute(text("SHOW TABLES"))
            tables = [row[0] for row in result]
            logger.info(f"Tables created: {tables}")
        
        logger.info("Database reset completed successfully!")
        
    except Exception as e:
        logger.error(f"Error during database reset: {str(e)}")
        raise e

def create_default_admin_user():
    """
    Create a default admin user for initial access
    """
    try:
        from app.database import SessionLocal
        from app.utils.auth import get_password_hash
        
        logger.info("Creating default admin user...")
        
        db = SessionLocal()
        
        # Check if admin user already exists
        existing_admin = db.query(User).filter(User.email == "admin@pharmasynq.com").first()
        if existing_admin:
            logger.info("Admin user already exists, skipping creation")
            db.close()
            return
        
        # Create admin user
        admin_user = User(
            name="System Administrator",
            email="admin@pharmasynq.com",
            password_hash=get_password_hash("admin123"),  # Change this password!
            role="admin"
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        logger.info(f"Admin user created successfully!")
        logger.info("Login credentials:")
        logger.info("Email: admin@pharmasynq.com")
        logger.info("Password: admin123")
        logger.info("⚠️  IMPORTANT: Change the default password after first login!")
        
        db.close()
        
    except Exception as e:
        logger.error(f"Error creating admin user: {str(e)}")
        # Don't raise here, as database reset was successful

def main():
    """
    Main function to execute database reset
    """
    try:
        print("🔄 PharmaSynq Database Reset Utility")
        print("=====================================")
        print()
        
        # Confirm reset
        confirm = input("⚠️  This will DELETE ALL data in the database. Are you sure? (type 'yes' to confirm): ")
        if confirm.lower() != 'yes':
            print("Database reset cancelled.")
            return
        
        print()
        reset_database()
        print()
        create_default_admin_user()
        print()
        print("✅ Database reset completed successfully!")
        print("🏥 Your pharmacy management system is ready to use with clean data.")
        print()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()