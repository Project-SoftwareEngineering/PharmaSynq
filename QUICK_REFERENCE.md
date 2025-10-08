# 🚀 Pharmacy Management System - Quick Reference

## ⚡ Quick Start Commands

### Setup (One-time)
```bash
# 1. Backend Setup
cd backend
pip install -r requirements.txt
python setup_database.py

# 2. Frontend Setup  
cd frontend
npm install

# 3. Start Both Services
# Terminal 1 (Backend):
cd backend && python -m uvicorn main:app --reload

# Terminal 2 (Frontend):
cd frontend && npm start
```

### Access Points
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs  
- **Frontend App**: http://localhost:3000
- **Login**: username=`root`, password=`root`

---

## 📁 Key Files & Their Purpose

### Essential Backend Files
| File | Purpose |
|------|---------|
| `main.py` | FastAPI app entry point, routes setup |
| `setup_database.py` | **Auto-creates database & tables** |
| `app/database.py` | MySQL connection configuration |
| `app/models/medicine.py` | Medicine inventory database model |
| `app/api/medicines.py` | Medicine management API endpoints |
| `app/api/simple_auth.py` | Login system (no JWT) |
| `requirements.txt` | Python dependencies list |
| `.env` | Database credentials & settings |

### Essential Frontend Files
| File | Purpose |
|------|---------|
| `src/App.js` | Main React app & routing |
| `src/pages/Dashboard.js` | Analytics dashboard page |
| `src/pages/Inventory.js` | Medicine management page |
| `src/pages/Sales.js` | Point-of-sale system |
| `src/services/api.js` | Backend communication setup |
| `package.json` | Node.js dependencies |

---

## 🗄️ Database Tables Created Automatically

| Table | Contains |
|-------|----------|
| `medicines` | Medicine inventory (name, stock, price, expiry) |
| `sales` | Sales transactions (customer, total, date) |
| `sale_items` | Individual items in each sale |
| `prescriptions` | Doctor prescriptions |
| `suppliers` | Supplier contact information |
| `inventory_movements` | Stock changes tracking |
| `notifications` | System alerts & warnings |

---

## 🔌 Main API Endpoints

### Authentication
- `POST /api/auth/login` - Login with root/root
- `GET /api/auth/status` - Check auth status

### Medicine Management
- `GET /api/medicines` - List all medicines
- `POST /api/medicines` - Add new medicine
- `PUT /api/medicines/{id}` - Update medicine
- `DELETE /api/medicines/{id}` - Delete medicine

### Sales
- `GET /api/sales` - List sales transactions
- `POST /api/sales` - Create new sale
- `GET /api/sales/{id}` - Get sale details

### Dashboard
- `GET /api/dashboard/stats` - Overall statistics
- `GET /api/dashboard/recent-sales` - Recent transactions

---

## 🛠️ Common Tasks

### Add New Medicine via API
```bash
curl -X POST "http://localhost:8000/api/medicines" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Aspirin 100mg",
       "category": "Pain Relief", 
       "price": 30.0,
       "current_stock": 100,
       "reorder_level": 20,
       "expiry_date": "2025-12-31"
     }'
```

### Create a Sale
```bash
curl -X POST "http://localhost:8000/api/sales" \
     -H "Content-Type: application/json" \
     -d '{
       "customer_name": "John Doe",
       "payment_method": "cash",
       "items": [
         {
           "medicine_id": 1,
           "quantity": 2,
           "unit_price": 30.0
         }
       ]
     }'
```

### Check Database
```sql
mysql -u root -p
use pharmacy_db;
show tables;
select * from medicines limit 5;
```

---

## 🐛 Quick Troubleshooting

### Backend Not Starting
```bash
# Check MySQL is running
mysql -u root -p

# Reinstall dependencies
pip install -r requirements.txt

# Reset database
python setup_database.py
```

### Frontend Not Loading
```bash
# Clear cache & reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

### Database Issues
```sql
-- Reset database completely
DROP DATABASE pharmacy_db;
-- Then run: python setup_database.py
```

---

## 📊 System Architecture

```
Frontend (React)     Backend (FastAPI)     Database (MySQL)
     ↓                      ↓                     ↓
http://localhost:3000 → http://localhost:8000 → localhost:3306
     ↑                      ↑                     ↑
TailwindCSS UI       ← JSON API Responses  ← pharmacy_db
State Management     ← Authentication      ← 7 Tables
Routing             ← CORS Enabled        ← Auto-created
```

---

## 🎯 Project Features Overview

### ✅ Implemented
- **Inventory Management** - Add/edit/delete medicines, track stock
- **Sales System** - Point-of-sale with receipt generation  
- **Dashboard Analytics** - Sales stats, low stock alerts
- **Simple Authentication** - Username/password login
- **Auto Database Setup** - No manual database creation needed
- **Responsive UI** - Works on desktop and mobile
- **API Documentation** - Interactive docs at /docs

### 🚧 Ready to Add
- **JWT Authentication** - Secure token-based auth
- **User Roles** - Admin, pharmacist, cashier permissions
- **OCR Bill Processing** - Scan wholesaler bills
- **SMS Notifications** - Customer alerts
- **Advanced Reports** - PDF report generation
- **Barcode Integration** - Barcode scanning support

---

## 💡 Development Tips

1. **Always start with backend first** - Frontend needs API to be running
2. **Use /docs endpoint** - Interactive API testing at http://localhost:8000/docs
3. **Check browser console** - Frontend errors show in developer tools
4. **Database auto-resets** - Run `python setup_database.py` to reset everything
5. **Hot reload enabled** - Changes appear automatically in both frontend/backend
6. **Simple auth for now** - Username `root`, password `root` for everything

---

**Need detailed explanations? Check `COMPLETE_SETUP_GUIDE.md` for full documentation!**