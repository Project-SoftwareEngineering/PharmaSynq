# Pharmacy Management System

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**For Windows:**
```bash
.\setup.bat
```

**For Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend
python -m venv pharmacy_env
source pharmacy_env/bin/activate  # Windows: pharmacy_env\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database credentials
python main.py
```

#### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## 🔧 Configuration

Update `backend/.env` with your settings:
```env
DATABASE_URL=postgresql://username:password@localhost/pharmacy_db
SECRET_KEY=your-secret-key
REDIS_URL=redis://localhost:6379
```

## 🎯 Features

- ✅ Inventory Management
- ✅ OCR Bill Processing
- ✅ Sales & Billing
- ✅ Prescription Management
- ✅ Notifications & Alerts
- ✅ Dashboard Analytics
- ✅ User Authentication

## 🌐 Access Points

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 🔐 Default Credentials

- **Admin**: admin@pharmacy.com / admin123
- **Pharmacist**: pharmacist@pharmacy.com / pharma123

## 📚 Full Documentation

See [README.md](README.md) for complete documentation.