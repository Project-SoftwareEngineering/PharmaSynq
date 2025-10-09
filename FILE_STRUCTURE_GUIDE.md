# 📋 PharmaSynq File Structure & Functionality Guide

*Complete reference for what each file does in the PharmaSynq Pharmacy Management System*

---

## 🏥 **Project Overview**
PharmaSynq is a comprehensive pharmacy management system built with:
- **Backend**: FastAPI + SQLAlchemy + MySQL
- **Frontend**: React + Tailwind CSS + Zustand
- **Features**: Inventory management, OCR bill processing, sales tracking, prescription management

---

## 📁 **Root Directory Files**

### 📄 **Documentation Files**
| File | Purpose |
|------|---------|
| `README.md` | Main project documentation and setup instructions |
| `COMPLETE_SETUP_GUIDE.md` | Comprehensive setup guide for the entire system |
| `QUICKSTART.md` | Quick start guide for developers |
| `QUICK_REFERENCE.md` | Quick reference for common operations |
| `MYSQL_SETUP.md` | MySQL database setup instructions |
| `SETUP_MYSQL.md` | Alternative MySQL setup guide |
| `Wholesaler_Bill_Format_Guide.md` | Guide for wholesaler bill format and OCR processing |

### 🔧 **Setup & Utility Scripts**
| File | Purpose |
|------|---------|
| `setup.bat` | Windows batch script for automated project setup |
| `setup.sh` | Unix/Linux shell script for automated project setup |
| `reset_database.py` | Complete database reset with admin user creation |
| `reset_database_simple.py` | Simple database reset (drop and recreate tables) |
| `add_sample_data.py` | Adds clean sample data for testing purposes |
| `generate_sample_bill.py` | Creates sample wholesaler bill PDFs for OCR testing |
| `sample_wholesaler_bill.py` | Alternative sample bill generator |

### 📄 **Sample Files**
| File | Purpose |
|------|---------|
| `Sample_Wholesaler_Bill.pdf` | Original sample wholesaler bill for OCR testing |
| `Sample_Wholesaler_Bill_with_RxReq.pdf` | Updated sample bill with prescription requirement column |

### ⚙️ **Configuration Files**
| File | Purpose |
|------|---------|
| `.gitignore` | Git ignore rules for the project |

---

## 🖥️ **Backend Directory (`/backend/`)**

### 🚀 **Main Application Files**
| File | Purpose |
|------|---------|
| `main.py` | **FastAPI application entry point** - Sets up CORS, mounts static files, includes all API routers |
| `requirements.txt` | **Python dependencies** - All required packages for the backend |
| `alembic.ini` | **Database migration configuration** - Alembic settings for schema changes |

### 🔒 **Environment & Configuration**
| File | Purpose |
|------|---------|
| `.env` | **Environment variables** - Database URL, auth credentials, API keys |
| `.env.example` | **Environment template** - Example configuration for new setups |

### 🗄️ **Database Setup**
| File | Purpose |
|------|---------|
| `setup_database.py` | **Database initialization script** - Creates tables and initial data |
| `setup_mysql.sql` | **MySQL setup SQL script** - Database and user creation commands |
| `create_sample_data.py` | **Sample data generator** - Creates test data for development |

### 🐍 **Virtual Environment**
| Directory | Purpose |
|-----------|---------|
| `pharmacy_env/` | **Python virtual environment** - Isolated Python environment with all dependencies |

### 📁 **Upload Directories**
| Directory | Purpose |
|-----------|---------|
| `uploads/bills/` | **Uploaded wholesaler bills** - OCR-processed bill images/PDFs |
| `uploads/prescriptions/` | **Prescription uploads** - Customer prescription images |
| `generated_bills/` | **Generated sale bills** - PDF bills created for customers |

---

## 🏗️ **Backend App Structure (`/backend/app/`)**

### 🛠️ **Core Application Files**
| File | Purpose |
|------|---------|
| `database.py` | **Database connection & session management** - SQLAlchemy engine, session factory |
| `celery_app.py` | **Background task processing** - Celery configuration for async tasks |
| `tasks.py` | **Background tasks** - Email notifications, report generation |

### 🗂️ **API Endpoints (`/backend/app/api/`)**
| File | Purpose |
|------|---------|
| `simple_auth.py` | **Authentication endpoints** - Simple username/password login system |
| `auth.py` | **JWT authentication** - Token-based authentication (currently disabled) |
| `medicines.py` | **Medicine management** - CRUD operations for inventory |
| `medicines_temp.py` | **Temporary medicine operations** - Testing/development endpoints |
| `sales.py` | **Sales management** - Sales creation, history, bill generation |
| `wholesaler_bills.py` | **Wholesaler bill processing** - OCR upload, data confirmation |
| `dashboard.py` | **Dashboard data** - Statistics, low stock alerts, expiry warnings |
| `notifications.py` | **Notification system** - Alert management and delivery |

### 🏗️ **Data Models (`/backend/app/models/`)**
| File | Purpose |
|------|---------|
| `__init__.py` | **Database models** - SQLAlchemy ORM models for all entities:<br/>• `User` - System users (admin, pharmacist)<br/>• `Medicine` - Inventory items with full details<br/>• `Sale` - Sales transactions<br/>• `SalesItem` - Individual items in a sale<br/>• `WholesalerBill` - Wholesaler purchase records<br/>• `ExpiryDatabase` - Expiry tracking<br/>• `Notification` - System notifications<br/>• `Prescription` - Prescription uploads |

### 📋 **Data Schemas (`/backend/app/schemas/`)**
| File | Purpose |
|------|---------|
| `__init__.py` | **Pydantic schemas** - Request/response models:<br/>• User schemas (create, update, response)<br/>• Medicine schemas (CRUD operations)<br/>• Sale schemas (transaction processing)<br/>• OCR schemas (bill processing)<br/>• Notification schemas |

### 🛠️ **Services (`/backend/app/services/`)**
| File | Purpose |
|------|---------|
| `ocr_service.py` | **OCR processing service** - Extracts medicine data from wholesaler bills:<br/>• Mock OCR data generation<br/>• Bill text parsing<br/>• Medicine information extraction<br/>• Prescription requirement detection |
| `pdf_service.py` | **PDF generation service** - Creates customer bills using ReportLab |
| `notification_service.py` | **Notification service** - Manages system alerts and email notifications |

### 🔧 **Utilities (`/backend/app/utils/`)**
| File | Purpose |
|------|---------|
| `auth.py` | **Authentication utilities** - Password hashing, JWT token handling |

---

## 🎨 **Frontend Directory (`/frontend/`)**

### ⚙️ **Configuration Files**
| File | Purpose |
|------|---------|
| `package.json` | **Node.js dependencies** - React, Tailwind, and all frontend packages |
| `tailwind.config.js` | **Tailwind CSS configuration** - Custom styling and theme settings |
| `postcss.config.js` | **PostCSS configuration** - CSS processing pipeline |
| `.env` | **Frontend environment variables** - API URLs, feature flags |

### 🌐 **Public Assets (`/frontend/public/`)**
| File | Purpose |
|------|---------|
| `index.html` | **Main HTML template** - React app mounting point |

### 🏗️ **Source Code (`/frontend/src/`)**
| File | Purpose |
|------|---------|
| `App.js` | **Main React component** - Routing, authentication, app structure |
| `index.js` | **React entry point** - App rendering and initialization |
| `index.css` | **Global styles** - Tailwind imports and custom CSS |

### 📄 **Pages (`/frontend/src/pages/`)**
| File | Purpose |
|------|---------|
| `Login.js` | **Authentication page** - User login form and session management |
| `Dashboard.js` | **Main dashboard** - Overview stats, quick actions, alerts |
| `Inventory.js` | **Medicine inventory** - Stock management, search, edit medicines |
| `Sales.js` | **New sale creation** - Point of sale interface, cart management |
| `SalesHistory.js` | **Sales history** - Transaction history, bill downloads |
| `AddWholesalerBill.js` | **OCR bill processing** - Upload bills, review extracted data |
| `Notifications.js` | **System notifications** - Alerts for low stock, expiry, etc. |

### 🧩 **Components (`/frontend/src/components/`)**
*Reusable UI components for forms, modals, tables, etc.*

### 🔗 **Services (`/frontend/src/services/`)**
| File | Purpose |
|------|---------|
| `api.js` | **API client** - Axios configuration and HTTP interceptors |
| `index.js` | **Service exports** - Centralized service imports |

### 🏪 **State Management (`/frontend/src/store/`)**
*Zustand stores for global state management*

### 🎣 **Custom Hooks (`/frontend/src/hooks/`)**
*React custom hooks for common functionality*

---

## 🔄 **Data Flow & System Architecture**

### 📊 **Medicine Management Flow**
```
1. OCR Upload (AddWholesalerBill.js) 
   ↓
2. OCR Processing (ocr_service.py)
   ↓
3. Data Review & Confirmation (AddWholesalerBill.js)
   ↓
4. Database Storage (medicines.py API)
   ↓
5. Inventory Display (Inventory.js)
```

### 🛒 **Sales Flow**
```
1. Product Selection (Sales.js)
   ↓
2. Cart Management (Frontend State)
   ↓
3. Sale Creation (sales.py API)
   ↓
4. PDF Generation (pdf_service.py)
   ↓
5. Receipt & History (SalesHistory.js)
```

### 🔔 **Notification Flow**
```
1. System Events (Low Stock, Expiry)
   ↓
2. Background Processing (tasks.py)
   ↓
3. Notification Creation (notification_service.py)
   ↓
4. User Alerts (Notifications.js)
```

---

## 🎯 **Key Features by File**

### 🔍 **OCR Processing**
- **Primary**: `ocr_service.py` - Mock OCR with medicine extraction
- **Frontend**: `AddWholesalerBill.js` - Upload and review interface
- **API**: `wholesaler_bills.py` - OCR endpoints

### 📦 **Inventory Management**
- **Models**: `models/__init__.py` - Medicine model
- **API**: `medicines.py` - CRUD operations
- **Frontend**: `Inventory.js` - Stock management UI

### 💰 **Sales System**
- **Models**: `models/__init__.py` - Sale, SalesItem models
- **API**: `sales.py` - Transaction processing
- **PDF**: `pdf_service.py` - Bill generation
- **Frontend**: `Sales.js`, `SalesHistory.js` - POS interface

### 🔐 **Authentication**
- **Simple Auth**: `simple_auth.py` - Username/password
- **JWT**: `auth.py` - Token-based (disabled)
- **Frontend**: `Login.js` - Login interface
- **Utils**: `utils/auth.py` - Password hashing

### 📊 **Dashboard & Analytics**
- **API**: `dashboard.py` - Statistics endpoints
- **Frontend**: `Dashboard.js` - Overview interface

### 🔔 **Notifications**
- **Service**: `notification_service.py` - Alert management
- **Background**: `tasks.py` - Async processing
- **API**: `notifications.py` - Notification endpoints
- **Frontend**: `Notifications.js` - Alert display

---

## 🛠️ **Development & Maintenance Files**

### 🧪 **Testing & Development**
- `add_sample_data.py` - Clean test data
- `generate_sample_bill.py` - OCR test samples
- `create_sample_data.py` - Backend sample data

### 🔄 **Database Management**
- `reset_database_simple.py` - Quick reset
- `reset_database.py` - Full reset with admin
- `setup_database.py` - Initial setup
- `alembic.ini` - Migration config

### 📦 **Deployment**
- `requirements.txt` - Python dependencies
- `package.json` - Node.js dependencies
- `setup.bat`/`setup.sh` - Automated setup
- `.env.example` - Configuration template

---

## 🚀 **Getting Started Guide**

### 1. **Setup Files to Use**
- Run `setup.bat` (Windows) or `setup.sh` (Linux/Mac)
- Or follow `COMPLETE_SETUP_GUIDE.md`

### 2. **Key Configuration Files**
- Copy `.env.example` to `.env` in backend
- Update database credentials in `.env`

### 3. **Essential Commands**
```bash
# Reset database
python reset_database_simple.py

# Add sample data  
python add_sample_data.py

# Start backend
cd backend && uvicorn main:app --reload

# Start frontend
cd frontend && npm start
```

---

## 📈 **System Health Check**

### ✅ **Working Systems**
- Database models and connections
- OCR processing (mock data)
- Sales and inventory management
- PDF bill generation
- Simple authentication
- Responsive frontend

### ⚠️ **Areas for Enhancement**
- Add real OCR processing (install pdf2image)
- Implement JWT authentication
- Add input validation middleware
- Create deployment configurations
- Add comprehensive logging

---

*This document serves as a complete reference for understanding the PharmaSynq codebase structure and functionality.*