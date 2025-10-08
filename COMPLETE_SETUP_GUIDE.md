# 🏥 Pharmacy Management System - Complete Setup Guide

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Prerequisites](#prerequisites)
3. [Project Structure](#project-structure)
4. [Backend Setup](#backend-setup)
5. [Frontend Setup](#frontend-setup)
6. [Database Configuration](#database-configuration)
7. [File Explanations](#file-explanations)
8. [API Documentation](#api-documentation)
9. [Testing the System](#testing-the-system)
10. [Troubleshooting](#troubleshooting)
11. [Development Workflow](#development-workflow)

---

## 🎯 Project Overview

This is a **Full-Stack Pharmacy Management System** built with:
- **Backend**: FastAPI (Python) with MySQL database
- **Frontend**: React.js with TailwindCSS
- **Authentication**: Simple username/password (JWT disabled for now)
- **Features**: Inventory management, Sales tracking, Prescription handling, OCR bill processing, Notifications, Analytics dashboard

### Key Capabilities
✅ **Inventory Management** - Track medicines, stock levels, expiry dates
✅ **Sales Processing** - Point-of-sale system with receipt generation
✅ **Prescription Management** - Handle doctor prescriptions
✅ **OCR Bill Processing** - Scan wholesaler bills automatically
✅ **Notifications** - Low stock alerts, expiry warnings
✅ **Analytics Dashboard** - Sales reports, inventory insights
✅ **Supplier Management** - Track supplier information
✅ **Automated Database Setup** - No manual database creation needed

---

## 📚 Prerequisites

### Required Software
1. **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
2. **Node.js 16+** - [Download Node.js](https://nodejs.org/)
3. **MySQL Server 8.0+** - [Download MySQL](https://dev.mysql.com/downloads/mysql/)
4. **Git** - [Download Git](https://git-scm.com/)

### System Requirements
- **OS**: Windows 10+, macOS 10.15+, or Linux
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: At least 2GB free space
- **Network**: Internet connection for package downloads

### MySQL Setup
1. **Install MySQL Server** with these credentials:
   - **Username**: `root`
   - **Password**: `root`
   - **Port**: `3306` (default)

2. **Verify MySQL is running**:
   ```bash
   # Test connection
   mysql -u root -p
   # Enter password: root
   ```

---

## 🗂️ Project Structure

```
pharmacy-management-system/
├── backend/                    # Python FastAPI backend
│   ├── app/                   # Main application code
│   │   ├── api/              # API route handlers
│   │   ├── models/           # Database models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   └── utils/            # Utility functions
│   ├── alembic/              # Database migrations
│   ├── uploads/              # File uploads storage
│   ├── generated_bills/      # Generated PDF bills
│   ├── main.py              # FastAPI application entry point
│   ├── requirements.txt     # Python dependencies
│   ├── setup_database.py    # Auto database setup script
│   └── .env.example         # Environment variables template
├── frontend/                 # React.js frontend
│   ├── src/                 # Source code
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/          # Main application pages
│   │   ├── services/       # API communication
│   │   ├── store/          # State management
│   │   └── utils/          # Frontend utilities
│   ├── public/             # Static assets
│   ├── package.json        # Node.js dependencies
│   └── tailwind.config.js  # TailwindCSS configuration
├── README.md               # Project documentation
├── SETUP_MYSQL.md         # Quick setup guide
└── MYSQL_SETUP.md         # Detailed MySQL guide
```

---

## 🔧 Backend Setup

### Step 1: Navigate to Backend Directory
```bash
cd c:\Users\dpsvi\OneDrive\Desktop\Coding\Software Engineering\Project\pharmacy-management-system\backend
```

### Step 2: Create Python Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv pharmacy_env

# Activate virtual environment
# On Windows Git Bash/MINGW:
source pharmacy_env/Scripts/activate
# On Windows Command Prompt:
pharmacy_env\Scripts\activate
# On macOS/Linux:
source pharmacy_env/bin/activate
```

### Step 3: Install Python Dependencies
```bash
# Install all required packages
pip install -r requirements.txt
```

**What gets installed:**
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `sqlalchemy` - Database ORM
- `pymysql` - MySQL database driver
- `python-multipart` - File upload support
- `python-dotenv` - Environment variables
- `pillow` - Image processing
- `reportlab` - PDF generation
- `pytesseract` - OCR processing

### Step 4: Set Up Environment Variables
```bash
# Copy environment template
cp .env.example .env
```

**The .env file contains:**
```env
# Database - MySQL with root/root credentials
DATABASE_URL=mysql+pymysql://root:root@localhost:3306/pharmacy_db

# Authentication - Simple username/password (no JWT)
ADMIN_USERNAME=root
ADMIN_PASSWORD=root

# Redis (for background tasks - optional)
REDIS_URL=redis://localhost:6379

# Email Configuration (optional)
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_FROM=your-email@gmail.com
```

### Step 5: Auto-Setup Database
```bash
# This script automatically creates database and tables
python setup_database.py
```

**What this script does:**
1. Connects to MySQL server using root/root credentials
2. Creates `pharmacy_db` database if it doesn't exist
3. Sets UTF8MB4 character encoding for Unicode support
4. Creates all necessary tables using SQLAlchemy models
5. Verifies the setup completed successfully

### Step 6: Start the Backend Server
```bash
# Start FastAPI development server
python -m uvicorn main:app --reload
```

**Server will be available at:**
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

---

## 🎨 Frontend Setup

### Step 1: Navigate to Frontend Directory
```bash
cd c:\Users\dpsvi\OneDrive\Desktop\Coding\Software Engineering\Project\pharmacy-management-system\frontend
```

### Step 2: Install Node.js Dependencies
```bash
# Install all frontend packages
npm install
```

**What gets installed:**
- `react` - UI library
- `react-router-dom` - Routing
- `axios` - HTTP client for API calls
- `tailwindcss` - CSS framework
- `zustand` - State management
- `recharts` - Charts and analytics
- `react-hot-toast` - Notifications
- `lucide-react` - Icons

### Step 3: Start Frontend Development Server
```bash
# Start React development server
npm start
```

**Frontend will be available at:**
- **Application**: http://localhost:3000

---

## 🗄️ Database Configuration

### Database Schema Overview

The system automatically creates these tables:

#### Core Tables
1. **`medicines`** - Medicine inventory
   - `id`, `name`, `category`, `price`, `current_stock`
   - `reorder_level`, `expiry_date`, `supplier_id`

2. **`sales`** - Sales transactions
   - `id`, `sale_date`, `customer_name`, `total_amount`
   - `payment_method`, `created_at`

3. **`sale_items`** - Individual items in each sale
   - `id`, `sale_id`, `medicine_id`, `quantity`, `unit_price`

4. **`prescriptions`** - Doctor prescriptions
   - `id`, `patient_name`, `doctor_name`, `medicines`
   - `instructions`, `created_at`

5. **`suppliers`** - Supplier information
   - `id`, `name`, `contact_person`, `phone`, `email`, `address`

6. **`inventory_movements`** - Stock movement tracking
   - `id`, `medicine_id`, `movement_type`, `quantity`
   - `reference`, `created_at`

7. **`notifications`** - System notifications
   - `id`, `type`, `title`, `message`, `is_read`, `created_at`

### Database Relationships
- **Sales ↔ Sale Items**: One-to-many (one sale has multiple items)
- **Medicines ↔ Sale Items**: One-to-many (one medicine can be in multiple sales)
- **Suppliers ↔ Medicines**: One-to-many (one supplier provides multiple medicines)
- **Medicines ↔ Inventory Movements**: One-to-many (medicine stock changes)

---

## 📁 File Explanations

### Backend Files

#### Core Application Files

**`main.py`** - FastAPI Application Entry Point
```python
# What it does:
- Creates FastAPI application instance
- Sets up CORS middleware for frontend communication
- Mounts static file directories for uploads and bills
- Includes all API routers
- Creates database tables on startup
```

**`app/database.py`** - Database Configuration
```python
# What it does:
- Configures SQLAlchemy engine for MySQL
- Sets up database connection with proper charset
- Provides database session management
- Handles connection pooling and recycling
```

**`setup_database.py`** - Automated Database Setup
```python
# What it does:
- Connects to MySQL server without specifying database
- Creates pharmacy_db database automatically
- Imports all models to register with SQLAlchemy
- Creates all tables using Base.metadata.create_all()
- Provides success/error feedback
```

#### Database Models (`app/models/`)

**`medicine.py`** - Medicine Inventory Model
```python
# Defines:
- Medicine table structure
- Fields: name, category, price, stock, expiry_date
- Relationships with sales and inventory movements
- Validation rules and constraints
```

**`sale.py`** - Sales Transaction Models
```python
# Defines:
- Sales table for transaction headers
- SaleItem table for individual line items
- Payment method tracking
- Customer information
- Timestamps and totals
```

**`user.py`** - User Management (Currently Simple)
```python
# Defines:
- Basic user structure (simplified for now)
- Will be expanded when JWT is enabled
- Role-based access control foundation
```

#### API Routes (`app/api/`)

**`simple_auth.py`** - Authentication Endpoints
```python
# Provides:
- POST /api/auth/login - Simple username/password check
- GET /api/auth/status - Authentication status
- No JWT tokens (simplified for now)
- Uses environment variables for credentials
```

**`medicines.py`** - Medicine Management API
```python
# Endpoints:
- GET /api/medicines - List all medicines
- POST /api/medicines - Add new medicine
- PUT /api/medicines/{id} - Update medicine
- DELETE /api/medicines/{id} - Delete medicine
- GET /api/medicines/low-stock - Low stock alerts
```

**`sales.py`** - Sales Management API
```python
# Endpoints:
- GET /api/sales - List sales with pagination
- POST /api/sales - Create new sale
- GET /api/sales/{id} - Get sale details
- GET /api/sales/stats - Sales statistics
- POST /api/sales/{id}/receipt - Generate PDF receipt
```

**`dashboard.py`** - Analytics Dashboard API
```python
# Endpoints:
- GET /api/dashboard/stats - Overall statistics
- GET /api/dashboard/recent-sales - Recent transactions
- GET /api/dashboard/low-stock - Stock alerts
- GET /api/dashboard/revenue - Revenue analytics
```

#### Services (`app/services/`)

**`ocr_service.py`** - OCR Processing
```python
# Functions:
- extract_text_from_image() - Uses Tesseract OCR
- parse_wholesaler_bill() - Extracts medicine data
- validate_extracted_data() - Data quality checks
- process_bill_image() - Complete bill processing workflow
```

**`pdf_service.py`** - PDF Generation
```python
# Functions:
- generate_sale_receipt() - Creates customer receipts
- generate_inventory_report() - Stock reports
- generate_sales_report() - Sales analytics PDF
- Uses ReportLab for professional PDF formatting
```

**`notification_service.py`** - Notification System
```python
# Functions:
- create_notification() - Add new notifications
- check_low_stock() - Monitor inventory levels
- check_expiry_dates() - Monitor medicine expiry
- send_alerts() - Trigger notifications
```

### Frontend Files

#### Main Application (`src/`)

**`App.js`** - Main React Application
```javascript
// What it does:
- Sets up React Router for navigation
- Provides global state management with Zustand
- Handles authentication state
- Renders main layout and routing
```

**`index.js`** - Application Entry Point
```javascript
// What it does:
- Renders React app to DOM
- Sets up TailwindCSS styling
- Configures hot reloading for development
```

#### Pages (`src/pages/`)

**`Dashboard.js`** - Main Dashboard Page
```javascript
// Features:
- Overview statistics cards
- Recent sales list
- Low stock alerts
- Revenue charts
- Quick action buttons
```

**`Inventory.js`** - Medicine Inventory Management
```javascript
// Features:
- Medicine list with search and filters
- Add/edit medicine forms
- Stock level indicators
- Expiry date warnings
- Bulk operations
```

**`Sales.js`** - Point of Sale System
```javascript
// Features:
- Shopping cart interface
- Medicine search and selection
- Customer information input
- Payment processing
- Receipt generation
```

**`Login.js`** - Authentication Page
```javascript
// Features:
- Simple login form
- Username/password validation
- Error handling
- Redirect after successful login
```

#### Components (`src/components/`)

**`Layout.js`** - Main Application Layout
```javascript
// Provides:
- Navigation sidebar
- Top header with user info
- Main content area
- Responsive design
```

**`MedicineCard.js`** - Medicine Display Component
```javascript
// Shows:
- Medicine name and category
- Current stock level
- Price information
- Expiry date with color coding
- Quick action buttons
```

**`SalesChart.js`** - Sales Analytics Chart
```javascript
// Features:
- Revenue trend visualization
- Daily/weekly/monthly views
- Interactive chart using Recharts
- Export functionality
```

#### Services (`src/services/`)

**`api.js`** - API Communication
```javascript
// Provides:
- Axios configuration for backend communication
- Base URL setup (http://localhost:8000/api)
- Request/response interceptors
- Error handling
- Authentication headers
```

**`authService.js`** - Authentication Service
```javascript
// Functions:
- login() - Authenticate user
- logout() - Clear session
- getCurrentUser() - Get user info
- isAuthenticated() - Check auth status
```

#### State Management (`src/store/`)

**`useStore.js`** - Global State with Zustand
```javascript
// Manages:
- User authentication state
- Medicine inventory data
- Sales transaction data
- Notifications
- UI state (loading, errors)
```

---

## 🔌 API Documentation

### Authentication Endpoints

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "root",
  "password": "root"
}

Response:
{
  "message": "Login successful",
  "success": true,
  "user": {
    "username": "root",
    "role": "admin"
  }
}
```

### Medicine Management

#### Get All Medicines
```http
GET /api/medicines
Response: [
  {
    "id": 1,
    "name": "Paracetamol 500mg",
    "category": "Pain Relief",
    "price": 50.0,
    "current_stock": 100,
    "reorder_level": 20,
    "expiry_date": "2025-12-31"
  }
]
```

#### Add New Medicine
```http
POST /api/medicines
Content-Type: application/json

{
  "name": "Aspirin 100mg",
  "category": "Pain Relief",
  "price": 30.0,
  "current_stock": 50,
  "reorder_level": 10,
  "expiry_date": "2025-06-30",
  "supplier_id": 1
}
```

### Sales Management

#### Create Sale
```http
POST /api/sales
Content-Type: application/json

{
  "customer_name": "John Doe",
  "payment_method": "cash",
  "items": [
    {
      "medicine_id": 1,
      "quantity": 2,
      "unit_price": 50.0
    }
  ]
}
```

### Dashboard Analytics

#### Get Statistics
```http
GET /api/dashboard/stats
Response:
{
  "total_medicines": 150,
  "total_sales": 1250,
  "low_stock_count": 5,
  "total_revenue": 125000.0,
  "recent_sales": [...],
  "top_selling_medicines": [...]
}
```

---

## 🧪 Testing the System

### Step 1: Verify Backend is Running
```bash
# Check health endpoint
curl http://localhost:8000/health

# Expected response:
{"status": "healthy"}
```

### Step 2: Test Authentication
```bash
# Test login
curl -X POST "http://localhost:8000/api/auth/login" \
     -H "Content-Type: application/json" \
     -d '{"username": "root", "password": "root"}'
```

### Step 3: Test Medicine API
```bash
# Add a test medicine
curl -X POST "http://localhost:8000/api/medicines" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Test Medicine",
       "category": "Test Category",
       "price": 100.0,
       "current_stock": 50,
       "reorder_level": 10,
       "expiry_date": "2025-12-31"
     }'

# Get all medicines
curl http://localhost:8000/api/medicines
```

### Step 4: Test Frontend
1. Open http://localhost:3000
2. Login with username: `root`, password: `root`
3. Navigate through different sections:
   - Dashboard (overview)
   - Inventory (medicine management)
   - Sales (point of sale)
   - Analytics (reports)

### Step 5: Test Database Connection
```bash
# Connect to MySQL and verify tables
mysql -u root -p
use pharmacy_db;
show tables;
select * from medicines limit 5;
```

---

## 🐛 Troubleshooting

### Common Backend Issues

#### 1. MySQL Connection Error
```
Error: Can't connect to MySQL server
```
**Solutions:**
- Verify MySQL is running: `systemctl status mysql` (Linux) or check Windows Services
- Test connection: `mysql -u root -p`
- Check MySQL port 3306 is available
- Verify credentials in `.env` file

#### 2. Database Creation Failed
```
Error: Database 'pharmacy_db' already exists
```
**Solutions:**
```sql
-- Drop and recreate database
DROP DATABASE pharmacy_db;
-- Run setup script again
python setup_database.py
```

#### 3. Import Errors
```
ModuleNotFoundError: No module named 'pymysql'
```
**Solutions:**
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Or install specific package
pip install PyMySQL==1.1.0
```

#### 4. Port Already in Use
```
Error: Port 8000 is already in use
```
**Solutions:**
```bash
# Find and kill process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Or use different port
uvicorn main:app --port 8001 --reload
```

### Common Frontend Issues

#### 1. Node Modules Error
```
Error: Cannot resolve module
```
**Solutions:**
```bash
# Clear npm cache and reinstall
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

#### 2. CORS Error
```
Access to fetch blocked by CORS policy
```
**Solutions:**
- Verify backend CORS settings in `main.py`
- Check frontend is running on http://localhost:3000
- Ensure backend allows this origin

#### 3. API Connection Failed
```
Network Error or 404 Not Found
```
**Solutions:**
- Verify backend is running on http://localhost:8000
- Check API base URL in `src/services/api.js`
- Test backend endpoints directly

### Database Issues

#### 1. Table Doesn't Exist
```
Table 'pharmacy_db.medicines' doesn't exist
```
**Solutions:**
```bash
# Run database setup again
python setup_database.py

# Or create tables manually
python -c "from app.database import engine; from app.models import Base; Base.metadata.create_all(bind=engine)"
```

#### 2. Character Encoding Issues
```
Incorrect string value for column
```
**Solutions:**
```sql
-- Set proper charset
ALTER DATABASE pharmacy_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## 🔄 Development Workflow

### Daily Development Process

#### 1. Start Development Environment
```bash
# Terminal 1: Start MySQL (if not running)
# Windows: Start MySQL service from Services
# Linux: sudo systemctl start mysql

# Terminal 2: Start Backend
cd backend
python -m uvicorn main:app --reload

# Terminal 3: Start Frontend
cd frontend
npm start
```

#### 2. Making Changes

**Backend Changes:**
- Edit Python files in `backend/app/`
- FastAPI auto-reloads on file changes
- Check http://localhost:8000/docs for API updates

**Frontend Changes:**
- Edit React files in `frontend/src/`
- React auto-reloads on file changes
- Changes appear immediately in browser

### Database Schema Changes

#### 1. Install Alembic (if not already)
```bash
pip install alembic
```

#### 2. Generate Migration
```bash
# After changing models in app/models/
alembic revision --autogenerate -m "Add new field to medicine table"
```

#### 3. Apply Migration
```bash
alembic upgrade head
```

### Testing Workflow

#### Unit Tests (Future Enhancement)
```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest tests/
```

#### Manual Testing Checklist
- [ ] Login/logout functionality
- [ ] Add/edit/delete medicines
- [ ] Create sales transactions
- [ ] Generate PDF receipts
- [ ] Dashboard statistics display
- [ ] Low stock notifications
- [ ] Search and filter functions

### Deployment Preparation

#### 1. Production Environment Variables
```env
# .env.production
DATABASE_URL=mysql+pymysql://prod_user:secure_password@db_host:3306/pharmacy_db
ADMIN_USERNAME=admin
ADMIN_PASSWORD=secure_admin_password
SECRET_KEY=your-production-secret-key
```

#### 2. Build Frontend for Production
```bash
cd frontend
npm run build
```

#### 3. Production Server Setup
```bash
# Install production server
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000
```

---

## 🚀 Next Steps & Future Enhancements

### Immediate Improvements
1. **Enable JWT Authentication** - Add secure token-based auth
2. **Add User Roles** - Admin, Pharmacist, Cashier roles
3. **Implement Logging** - Add comprehensive logging system
4. **Add Unit Tests** - Test coverage for all endpoints
5. **Error Handling** - Improve error messages and handling

### Feature Enhancements
1. **Barcode Scanning** - Integration with barcode scanners
2. **SMS Notifications** - Customer notification system
3. **Accounting Integration** - Export to accounting software
4. **Multi-branch Support** - Support multiple pharmacy locations
5. **Advanced Analytics** - More detailed reporting and insights

### Performance Optimizations
1. **Database Indexing** - Add indexes for frequently queried columns
2. **Caching** - Implement Redis caching for frequent queries
3. **Background Tasks** - Use Celery for heavy operations
4. **API Rate Limiting** - Protect against API abuse
5. **Database Connection Pooling** - Optimize database connections

---

## 📞 Support & Resources

### Documentation
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://reactjs.org/docs/
- **MySQL**: https://dev.mysql.com/doc/
- **TailwindCSS**: https://tailwindcss.com/docs

### Getting Help
- Check this documentation first
- Review error messages carefully
- Test individual components
- Use browser developer tools for frontend issues
- Check server logs for backend issues

### Development Tips
- Use the interactive API docs at http://localhost:8000/docs
- Enable browser developer tools for debugging
- Keep backend and frontend running simultaneously during development
- Regularly backup your database during development
- Use version control (Git) to track changes

---

**🎉 Congratulations! You now have a complete understanding of the Pharmacy Management System setup and architecture. Happy coding!**