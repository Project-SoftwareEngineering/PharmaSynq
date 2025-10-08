# PharmaSynq - Pharmacy Management System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18+-blue.svg)](https://reactjs.org)
[![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)](https://mysql.com)

A comprehensive pharmacy management system built with FastAPI (backend) and React (frontend). PharmaSynq helps pharmacies manage their inventory, sales, customer records, and provides automated alerts for low stock and expiring medicines with smart MRP-based pricing calculations.

## 🏗️ System Architecture

```
pharmacy-management-system/
├── backend/                 # FastAPI Python Backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic services
│   │   └── utils/          # Utility functions
│   ├── uploads/            # File uploads storage
│   ├── generated_bills/    # Generated PDF bills
│   └── requirements.txt    # Python dependencies
└── frontend/               # React Frontend
    ├── src/
    │   ├── components/     # React components
    │   ├── pages/          # Page components
    │   ├── services/       # API services
    │   └── store/          # State management
    └── package.json        # Node dependencies
```

## 🚀 Features

### 📋 Core Modules

1. **Inventory Management**
   - Medicine catalog with batch tracking
   - Stock level monitoring
   - Expiry date management
   - Category and manufacturer filtering

2. **OCR-Based Bill Processing**
   - Upload wholesaler bills (PDF/Images)
   - Automatic data extraction using Tesseract OCR
   - Manual verification and correction
   - Automatic stock updates

3. **Sales & Billing**
   - Point-of-sale interface with real-time search
   - **Smart Pricing**: MRP-based calculation (MRP = Base Amount + 5% Tax)
   - Medicine search and cart management
   - Prescription validation for controlled medicines
   - Automated PDF bill generation
   - Customer information management

4. **Prescription Management**
   - Prescription upload and storage
   - Prescription requirement enforcement
   - Admin verification system

5. **Notification & Alert System**
   - Expiry date alerts (30 days advance)
   - Low stock notifications
   - Automated daily/weekly checks via Celery
   - Real-time dashboard notifications

6. **User Authentication & Authorization**
   - JWT-based authentication
   - Role-based access (Admin/Pharmacist)
   - Secure password hashing

7. **Dashboard & Analytics**
   - Real-time statistics
   - Sales analytics and charts
   - Top-selling medicines
   - Monthly revenue tracking

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT with python-jose
- **OCR**: Tesseract (pytesseract)
- **PDF Generation**: ReportLab
- **Task Queue**: Celery + Redis
- **File Upload**: python-multipart

### Frontend
- **Framework**: React 18
- **Styling**: TailwindCSS
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Routing**: React Router v6
- **Charts**: Recharts
- **UI Components**: Headless UI
- **Notifications**: React Hot Toast

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- PostgreSQL
- Redis (for Celery tasks)
- Tesseract OCR

### Backend Setup

1. **Clone and Navigate**
   ```bash
   git clone <repository-url>
   cd pharmacy-management-system/backend
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv pharmacy_env
   source pharmacy_env/bin/activate  # On Windows: pharmacy_env\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Setup**
   ```bash
   # Create PostgreSQL database
   createdb pharmacy_db
   
   # Copy and configure environment variables
   cp .env.example .env
   # Edit .env with your database credentials and settings
   ```

5. **Database Migration**
   ```bash
   # Initialize Alembic (if needed)
   alembic init alembic
   
   # Create and run migrations
   alembic revision --autogenerate -m "Initial migration"
   alembic upgrade head
   ```

6. **Install Tesseract OCR**
   - **Windows**: Download from [GitHub releases](https://github.com/UB-Mannheim/tesseract/wiki)
   - **Ubuntu**: `sudo apt-get install tesseract-ocr`
   - **macOS**: `brew install tesseract`

7. **Start Backend Server**
   ```bash
   python main.py
   # Server runs on http://localhost:8000
   ```

8. **Start Celery Worker (Optional)**
   ```bash
   # In a separate terminal
   celery -A app.celery_app worker --loglevel=info
   
   # Start Celery Beat for scheduled tasks
   celery -A app.celery_app beat --loglevel=info
   ```

### Frontend Setup

1. **Navigate to Frontend**
   ```bash
   cd ../frontend
   ```

2. **Install Dependencies**
   ```bash
   npm install
   ```

3. **Start Development Server**
   ```bash
   npm start
   # Application runs on http://localhost:3000
   ```

## 🔧 Configuration

### Environment Variables (.env)

```env
# Database
DATABASE_URL=postgresql://username:password@localhost/pharmacy_db

# JWT
SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Redis (for Celery)
REDIS_URL=redis://localhost:6379

# Email Configuration
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_FROM=your-email@gmail.com

# Pharmacy Details
PHARMACY_NAME=ABC Pharmacy
PHARMACY_ADDRESS=123 Main Street, City, State - 123456
PHARMACY_PHONE=+1-234-567-8900
PHARMACY_EMAIL=info@abcpharmacy.com
PHARMACY_GST=22AAAAA0000A1Z5
```

## 📊 Database Schema

### Key Tables

1. **medicines** - Medicine inventory
2. **sales** - Sales transactions
3. **sales_items** - Individual sale items
4. **wholesaler_bills** - Supplier bills
5. **prescriptions** - Uploaded prescriptions
6. **notifications** - System notifications
7. **users** - User accounts
8. **expiry_database** - Expiry tracking

## 🎯 Usage Workflow

### 1. Adding New Stock (OCR Process)
1. Navigate to "Add Bill" page
2. Upload wholesaler bill (PDF/Image)
3. System extracts data using OCR
4. Review and correct extracted data
5. Confirm to update inventory

### 2. Making a Sale
1. Go to "Sales" page
2. Search and add medicines to cart
3. Enter customer details (optional)
4. Upload prescription if required
5. Process sale and generate PDF bill

### 3. Monitoring System
1. Dashboard shows key metrics
2. Notifications alert for expiry/low stock
3. Inventory page for stock management
4. Sales history for transaction tracking

## 🔒 Default Users

Create initial users via API or Django admin:

```python
# Admin User
{
    "name": "Admin User",
    "email": "admin@pharmacy.com",
    "password": "admin123",
    "role": "admin"
}

# Pharmacist User
{
    "name": "Pharmacist",
    "email": "pharmacist@pharmacy.com", 
    "password": "pharma123",
    "role": "pharmacist"
}
```

## 📡 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key API Endpoints

```
Authentication:
POST /api/auth/login
POST /api/auth/register
GET  /api/auth/me

Medicines:
GET    /api/medicines
POST   /api/medicines
GET    /api/medicines/search
GET    /api/medicines/expiring/soon
GET    /api/medicines/stock/low

Sales:
POST   /api/sales
GET    /api/sales
POST   /api/sales/{id}/prescription

Wholesaler Bills:
POST   /api/wholesaler-bills/upload-ocr
POST   /api/wholesaler-bills/confirm-ocr

Notifications:
GET    /api/notifications
PUT    /api/notifications/{id}/read
POST   /api/notifications/run-all-checks

Dashboard:
GET    /api/dashboard/stats
GET    /api/dashboard/recent-sales
```

## 🔄 Scheduled Tasks

Celery tasks run automatically:

- **Daily 8 AM**: Low stock check
- **Sunday 9 AM**: Expiry notifications
- **Daily Midnight**: Update expiry status

Manual triggers available via API endpoints.

## 🎨 Frontend Features

### Pages
- **Login**: Secure authentication
- **Dashboard**: Overview and analytics
- **Inventory**: Medicine management
- **Sales**: Point-of-sale interface
- **Add Bill**: OCR bill processing
- **Sales History**: Transaction history
- **Notifications**: Alert center

### UI Components
- Responsive design with TailwindCSS
- Dark/Light theme support
- Toast notifications
- Loading states
- Form validation
- Data tables with sorting/filtering

## 🧪 Testing

### Backend Testing
```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Frontend Testing
```bash
# Run tests
npm test

# Run tests with coverage
npm run test -- --coverage
```

## 🚀 Production Deployment

### Backend (Docker)
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend (Build)
```bash
npm run build
# Deploy 'build' folder to web server
```

### Environment Setup
- Use environment variables for sensitive data
- Configure PostgreSQL for production
- Set up Redis for Celery
- Configure reverse proxy (Nginx)
- SSL certificate setup

## 🔧 Troubleshooting

### Common Issues

1. **OCR Not Working**
   - Ensure Tesseract is installed and in PATH
   - Check tesseract_cmd path in ocr_service.py

2. **Database Connection Error**
   - Verify PostgreSQL is running
   - Check DATABASE_URL in .env

3. **Celery Tasks Not Running**
   - Ensure Redis is running
   - Start Celery worker and beat processes

4. **Frontend API Calls Failing**
   - Check backend server is running
   - Verify CORS settings
   - Check proxy configuration in package.json

## 📈 Future Enhancements

- [ ] Barcode scanning support
- [ ] Mobile app (React Native)
- [ ] Multi-location support
- [ ] Advanced reporting
- [ ] SMS notifications
- [ ] Integration with payment gateways
- [ ] Cloud storage for files
- [ ] Backup/restore functionality

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Support

For support and questions:
- Create an issue on GitHub
- Email: support@pharmacyms.com

---

**Built with ❤️ for modern pharmacy management**