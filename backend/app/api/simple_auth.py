"""
Simple Authentication (No JWT) - Just username/password check
"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    message: str
    success: bool
    user: dict

@router.post("/login", response_model=LoginResponse)
def login(login_data: LoginRequest):
    """Simple login - just check username and password"""
    
    admin_username = os.getenv("ADMIN_USERNAME", "root")
    admin_password = os.getenv("ADMIN_PASSWORD", "root")
    
    if login_data.username == admin_username and login_data.password == admin_password:
        return LoginResponse(
            message="Login successful",
            success=True,
            user={
                "username": login_data.username,
                "role": "admin"
            }
        )
    else:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

@router.get("/status")
def auth_status():
    """Check authentication status"""
    return {
        "auth_type": "simple",
        "jwt_enabled": False,
        "message": "Simple username/password authentication active"
    }

# Simple dependency for protecting routes (optional)
def get_current_user(username: str = "root"):
    """Simple user dependency - no real validation for now"""
    return {"username": username, "role": "admin"}