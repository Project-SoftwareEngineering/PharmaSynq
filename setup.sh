#!/bin/bash

# Pharmacy Management System Startup Script

echo "🏥 Starting Pharmacy Management System..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
echo "📋 Checking prerequisites..."

if ! command_exists python3; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    exit 1
fi

if ! command_exists node; then
    echo -e "${RED}❌ Node.js is not installed${NC}"
    exit 1
fi

if ! command_exists psql; then
    echo -e "${YELLOW}⚠️  PostgreSQL client not found. Make sure PostgreSQL is installed and running${NC}"
fi

if ! command_exists redis-cli; then
    echo -e "${YELLOW}⚠️  Redis client not found. Make sure Redis is installed and running${NC}"
fi

echo -e "${GREEN}✅ Prerequisites check completed${NC}"

# Setup Backend
echo "🔧 Setting up backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "pharmacy_env" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv pharmacy_env
fi

# Activate virtual environment
source pharmacy_env/bin/activate

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Copy environment file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating environment file..."
    cp .env.example .env
    echo -e "${YELLOW}⚠️  Please update .env file with your database credentials${NC}"
fi

# Run database migrations
echo "Running database migrations..."
alembic upgrade head

echo -e "${GREEN}✅ Backend setup completed${NC}"

# Setup Frontend
echo "🎨 Setting up frontend..."
cd ../frontend

# Install Node dependencies
echo "Installing Node.js dependencies..."
npm install

echo -e "${GREEN}✅ Frontend setup completed${NC}"

# Create sample data
echo "🗃️  Creating sample data..."
cd ../backend
python3 -c "
import asyncio
from sqlalchemy.orm import sessionmaker
from app.database import engine
from app.models import User
from app.utils.auth import get_password_hash
from datetime import datetime

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

# Create admin user
admin_user = db.query(User).filter(User.email == 'admin@pharmacy.com').first()
if not admin_user:
    admin_user = User(
        name='Admin User',
        email='admin@pharmacy.com',
        password_hash=get_password_hash('admin123'),
        role='admin'
    )
    db.add(admin_user)

# Create pharmacist user
pharmacist_user = db.query(User).filter(User.email == 'pharmacist@pharmacy.com').first()
if not pharmacist_user:
    pharmacist_user = User(
        name='Pharmacist',
        email='pharmacist@pharmacy.com',
        password_hash=get_password_hash('pharma123'),
        role='pharmacist'
    )
    db.add(pharmacist_user)

db.commit()
db.close()
print('Sample users created!')
"

echo -e "${GREEN}✅ Sample data created${NC}"

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "📖 Next steps:"
echo "1. Update backend/.env with your database and other configurations"
echo "2. Start the backend server:"
echo "   cd backend && python main.py"
echo "3. Start the frontend development server (in another terminal):"
echo "   cd frontend && npm start"
echo "4. Start Celery worker for background tasks (optional):"
echo "   cd backend && celery -A app.celery_app worker --loglevel=info"
echo ""
echo -e "${GREEN}🌐 Application will be available at:${NC}"
echo "   Frontend: http://localhost:3000"
echo "   Backend API: http://localhost:8000"
echo "   API Documentation: http://localhost:8000/docs"
echo ""
echo -e "${YELLOW}🔐 Default login credentials:${NC}"
echo "   Admin: admin@pharmacy.com / admin123"
echo "   Pharmacist: pharmacist@pharmacy.com / pharma123"