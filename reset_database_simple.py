#!/usr/bin/env python3
"""
Simple Database Reset Script - Just drops and recreates tables
"""

import sys
import os
from pathlib import Path

# Add the backend directory to the path
backend_dir = Path(__file__).parent / "backend"
sys.path.append(str(backend_dir))

from app.database import engine, Base
from app.models import *
from sqlalchemy import text

def reset_database_simple():
    """
    Simple database reset - drop and recreate all tables
    """
    try:
        print("🔄 Dropping all existing tables...")
        Base.metadata.drop_all(bind=engine)
        print("✅ All tables dropped!")
        
        print("🔄 Creating fresh tables...")
        Base.metadata.create_all(bind=engine)
        print("✅ All tables created!")
        
        # Show created tables
        with engine.connect() as connection:
            result = connection.execute(text("SHOW TABLES"))
            tables = [row[0] for row in result]
            print(f"📋 Tables in database: {tables}")
        
        print("✅ Database reset completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise e

if __name__ == "__main__":
    print("🔄 PharmaSynq Simple Database Reset")
    print("===================================")
    
    confirm = input("⚠️  This will DELETE ALL data. Type 'yes' to confirm: ")
    if confirm.lower() != 'yes':
        print("Reset cancelled.")
        exit()
    
    reset_database_simple()