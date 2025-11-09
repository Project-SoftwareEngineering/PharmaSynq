from pydantic import BaseModel, EmailStr
from datetime import datetime, date
from typing import Optional, List
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    PHARMACIST = "pharmacist"

class NotificationType(str, Enum):
    EXPIRY = "expiry"
    LOW_STOCK = "low_stock"

class ExpiryStatus(str, Enum):
    VALID = "valid"
    NEAR_EXPIRY = "near_expiry"
    EXPIRED = "expired"

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: UserRole = UserRole.PHARMACIST

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[UserRole] = None

class User(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Medicine Schemas
class MedicineBase(BaseModel):
    medicine_name: str
    salt_name: Optional[str] = None
    batch_no: str
    manufacturer: Optional[str] = None
    category: Optional[str] = None
    quantity_in_stock: int = 0
    cost_price_without_tax: Optional[float] = None
    cost_price_with_tax: Optional[float] = None
    mrp: float
    discount_percentage: float = 0.0
    is_prescription_required: bool = False
    expiry_date: date
    wholesaler_name: Optional[str] = None
    purchase_date: Optional[date] = None

class MedicineCreate(MedicineBase):
    pass

class MedicineUpdate(BaseModel):
    medicine_name: Optional[str] = None
    salt_name: Optional[str] = None
    batch_no: Optional[str] = None
    manufacturer: Optional[str] = None
    category: Optional[str] = None
    quantity_in_stock: Optional[int] = None
    cost_price_without_tax: Optional[float] = None
    cost_price_with_tax: Optional[float] = None
    mrp: Optional[float] = None
    discount_percentage: Optional[float] = None
    is_prescription_required: Optional[bool] = None
    expiry_date: Optional[date] = None
    wholesaler_name: Optional[str] = None
    purchase_date: Optional[date] = None

class Medicine(MedicineBase):
    id: int
    added_by: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class MedicineSearch(BaseModel):
    id: int
    medicine_name: str
    salt_name: Optional[str] = None
    batch_no: str
    manufacturer: Optional[str] = None
    quantity_in_stock: int
    mrp: float
    discount_percentage: float
    is_prescription_required: bool
    expiry_date: date
    
    class Config:
        from_attributes = True

# Wholesaler Bill Schemas
class WholesalerBillBase(BaseModel):
    bill_no: str
    wholesaler_name: str
    purchase_date: date
    medicine_id: int
    quantity_purchased: int
    gst_percentage: float = 18.0
    total_amount: float

class WholesalerBillCreate(WholesalerBillBase):
    pass

class WholesalerBill(WholesalerBillBase):
    id: int
    uploaded_bill_image: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# OCR Result Schema
class OCRResult(BaseModel):
    medicine_name: str
    salt_name: Optional[str] = None
    batch_no: str
    quantity: int
    cost_price_without_tax: float
    cost_price_with_tax: float
    mrp: float
    expiry_date: date
    manufacturer: Optional[str] = None
    wholesaler_name: Optional[str] = None
    is_prescription_required: Optional[bool] = False

class OCRExtractedData(BaseModel):
    medicines: List[OCRResult]
    bill_no: Optional[str] = None
    wholesaler_name: Optional[str] = None
    purchase_date: Optional[date] = None
    is_duplicate: Optional[bool] = False
    duplicate_info: Optional[dict] = None
    uploaded_file_path: Optional[str] = None

# Expiry Database Schemas
class ExpiryDatabaseBase(BaseModel):
    medicine_id: int
    batch_no: str
    expiry_date: date
    quantity_remaining: int
    status: ExpiryStatus = ExpiryStatus.VALID

class ExpiryDatabaseCreate(ExpiryDatabaseBase):
    pass

class ExpiryDatabase(ExpiryDatabaseBase):
    id: int
    created_at: datetime
    updated_at: datetime
    medicine: Optional[Medicine] = None
    
    class Config:
        from_attributes = True

# Sales Schemas
class SalesItemBase(BaseModel):
    medicine_id: int
    batch_no: str
    quantity_sold: int
    selling_price_per_unit: float
    tax_percentage: float = 18.0
    discount_percentage: float = 0.0

class SalesItemCreate(SalesItemBase):
    pass

class SalesItem(SalesItemBase):
    id: int
    sale_id: int
    subtotal: float
    medicine: Optional[MedicineSearch] = None
    
    class Config:
        from_attributes = True

class SaleBase(BaseModel):
    customer_name: Optional[str] = None
    customer_phone: Optional[str] = None
    prescription_uploaded: bool = False
    discount_applied: float = 0.0

class SaleCreate(SaleBase):
    items: List[SalesItemCreate]

class Sale(SaleBase):
    id: int
    invoice_no: str
    total_before_tax: float
    total_after_tax: float
    total_final_amount: float
    sold_by: int
    sold_at: datetime
    pdf_path: Optional[str] = None
    sales_items: List[SalesItem] = []
    sold_by_user: Optional[User] = None
    
    class Config:
        from_attributes = True

# Prescription Schemas
class PrescriptionBase(BaseModel):
    sale_id: int
    file_path: str

class PrescriptionCreate(PrescriptionBase):
    pass

class Prescription(PrescriptionBase):
    id: int
    verified: bool = False
    uploaded_at: datetime
    
    class Config:
        from_attributes = True

# Notification Schemas
class NotificationBase(BaseModel):
    type: NotificationType
    message: str
    medicine_id: Optional[int] = None

class NotificationCreate(NotificationBase):
    pass

class Notification(NotificationBase):
    id: int
    created_at: datetime
    read: bool = False
    medicine: Optional[MedicineSearch] = None
    
    class Config:
        from_attributes = True

# Dashboard Schemas
class DashboardStats(BaseModel):
    total_medicines: int
    low_stock_count: int
    expiring_soon_count: int
    expired_count: int
    total_sales_today: int
    revenue_today: float
    unread_notifications: int

# Search and Filter Schemas
class MedicineSearchQuery(BaseModel):
    query: Optional[str] = None
    category: Optional[str] = None
    manufacturer: Optional[str] = None
    prescription_required: Optional[bool] = None
    in_stock_only: bool = True