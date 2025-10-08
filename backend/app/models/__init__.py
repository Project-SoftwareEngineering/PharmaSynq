from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Date, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="pharmacist")  # admin, pharmacist
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    medicines_added = relationship("Medicine", back_populates="added_by_user")
    sales = relationship("Sale", back_populates="sold_by_user")

class Medicine(Base):
    __tablename__ = "medicines"
    
    id = Column(Integer, primary_key=True, index=True)
    medicine_name = Column(String(255), nullable=False, index=True)
    salt_name = Column(String(255), index=True)
    batch_no = Column(String(100), nullable=False)
    manufacturer = Column(String(255))
    category = Column(String(100))  # tablet, syrup, injection, etc.
    quantity_in_stock = Column(Integer, default=0)
    cost_price_without_tax = Column(Float)
    cost_price_with_tax = Column(Float)
    mrp = Column(Float, nullable=False)
    discount_percentage = Column(Float, default=0.0)
    is_prescription_required = Column(Boolean, default=False)
    expiry_date = Column(Date, nullable=False)
    wholesaler_name = Column(String(255))
    purchase_date = Column(Date)
    added_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    added_by_user = relationship("User", back_populates="medicines_added")
    wholesaler_bills = relationship("WholesalerBill", back_populates="medicine")
    expiry_records = relationship("ExpiryDatabase", back_populates="medicine")
    sales_items = relationship("SalesItem", back_populates="medicine")

class WholesalerBill(Base):
    __tablename__ = "wholesaler_bills"
    
    id = Column(Integer, primary_key=True, index=True)
    bill_no = Column(String(100), nullable=False)
    wholesaler_name = Column(String(255), nullable=False)
    purchase_date = Column(Date, nullable=False)
    medicine_id = Column(Integer, ForeignKey("medicines.id"))
    quantity_purchased = Column(Integer, nullable=False)
    gst_percentage = Column(Float, default=18.0)
    total_amount = Column(Float, nullable=False)
    uploaded_bill_image = Column(String(500))  # File path
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    medicine = relationship("Medicine", back_populates="wholesaler_bills")

class ExpiryDatabase(Base):
    __tablename__ = "expiry_database"
    
    id = Column(Integer, primary_key=True, index=True)
    medicine_id = Column(Integer, ForeignKey("medicines.id"))
    batch_no = Column(String(100), nullable=False)
    expiry_date = Column(Date, nullable=False)
    quantity_remaining = Column(Integer, nullable=False)
    status = Column(String(50), default="valid")  # valid, near_expiry, expired
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    medicine = relationship("Medicine", back_populates="expiry_records")

class Sale(Base):
    __tablename__ = "sales"
    
    id = Column(Integer, primary_key=True, index=True)
    invoice_no = Column(String(100), unique=True, nullable=False)
    customer_name = Column(String(255))
    customer_phone = Column(String(20))
    prescription_uploaded = Column(Boolean, default=False)
    total_before_tax = Column(Float, nullable=False)
    total_after_tax = Column(Float, nullable=False)
    discount_applied = Column(Float, default=0.0)
    total_final_amount = Column(Float, nullable=False)
    sold_by = Column(Integer, ForeignKey("users.id"))
    sold_at = Column(DateTime, default=datetime.utcnow)
    pdf_path = Column(String(500))  # Path to generated bill PDF
    
    # Relationships
    sold_by_user = relationship("User", back_populates="sales")
    sales_items = relationship("SalesItem", back_populates="sale", cascade="all, delete-orphan")
    prescriptions = relationship("Prescription", back_populates="sale", cascade="all, delete-orphan")

class SalesItem(Base):
    __tablename__ = "sales_items"
    
    id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.id"))
    medicine_id = Column(Integer, ForeignKey("medicines.id"))
    batch_no = Column(String(100), nullable=False)
    quantity_sold = Column(Integer, nullable=False)
    selling_price_per_unit = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)
    tax_percentage = Column(Float, default=18.0)
    discount_percentage = Column(Float, default=0.0)
    
    # Relationships
    sale = relationship("Sale", back_populates="sales_items")
    medicine = relationship("Medicine", back_populates="sales_items")

class Prescription(Base):
    __tablename__ = "prescriptions"
    
    id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.id"))
    file_path = Column(String(500), nullable=False)
    verified = Column(Boolean, default=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    sale = relationship("Sale", back_populates="prescriptions")

class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(50), nullable=False)  # expiry, low_stock
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    read = Column(Boolean, default=False)
    medicine_id = Column(Integer, ForeignKey("medicines.id"), nullable=True)
    
    # Relationships
    medicine = relationship("Medicine")