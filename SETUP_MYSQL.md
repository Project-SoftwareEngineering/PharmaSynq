# Quick MySQL Setup for Pharmacy Management System

## Prerequisites
- MySQL Server installed and running
- Python 3.8+ installed

## Setup Steps

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Setup Environment
```bash
# Copy environment file
cp .env.example .env

# The .env file is already configured for:
# - MySQL with root/root credentials
# - Database: pharmacy_db
# - Simple authentication (no JWT)
```

### 3. Auto-Create Database and Tables
```bash
# This script will automatically:
# - Create the 'pharmacy_db' database
# - Create all tables
python setup_database.py
```

### 4. Start the Server
```bash
# Run the FastAPI server
python -m uvicorn main:app --reload
```

### 5. Access the Application
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### 6. Test Authentication
- **Username**: root
- **Password**: root

## What's Configured

✅ **Database**: MySQL with root/root credentials
✅ **Auto-Setup**: Database and tables created automatically
✅ **Simple Auth**: No JWT, just username/password check
✅ **All APIs**: Medicines, Sales, Dashboard, etc. ready to use

## API Endpoints

### Authentication
- `POST /api/auth/login` - Simple login
- `GET /api/auth/status` - Check auth status

### Core Features
- `GET /api/medicines` - List medicines
- `POST /api/medicines` - Add medicine
- `GET /api/sales` - List sales
- `POST /api/sales` - Create sale
- `GET /api/dashboard/stats` - Dashboard statistics

## Database Schema

The system automatically creates these tables:
- `medicines` - Medicine inventory
- `sales` - Sales transactions
- `sale_items` - Individual sale items
- `prescriptions` - Prescription management
- `suppliers` - Supplier information
- `inventory_movements` - Stock movements
- `notifications` - System notifications

## Troubleshooting

### MySQL Connection Issues
1. Ensure MySQL is running: `systemctl status mysql` (Linux) or check Windows Services
2. Test connection: `mysql -u root -p` (use password: root)
3. Check if port 3306 is available

### Database Setup Issues
1. If database exists, drop it: `DROP DATABASE pharmacy_db;`
2. Run setup again: `python setup_database.py`

### Permission Issues
1. Grant permissions: `GRANT ALL PRIVILEGES ON pharmacy_db.* TO 'root'@'localhost';`
2. Flush privileges: `FLUSH PRIVILEGES;`