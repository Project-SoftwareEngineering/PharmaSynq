-- MySQL Database Setup Script for Pharmacy Management System

-- Create database
CREATE DATABASE IF NOT EXISTS pharmacy_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user (optional, for security)
-- CREATE USER 'pharmacy_user'@'localhost' IDENTIFIED BY 'your_secure_password';
-- GRANT ALL PRIVILEGES ON pharmacy_db.* TO 'pharmacy_user'@'localhost';
-- FLUSH PRIVILEGES;

-- Use the database
USE pharmacy_db;

-- The tables will be created automatically by Alembic migrations
-- Just run: alembic upgrade head

-- Optional: Create indexes for better performance
-- These will be created automatically by the migration, but listed here for reference:

/*
-- Indexes for better query performance
CREATE INDEX idx_medicines_name ON medicines(name);
CREATE INDEX idx_medicines_category ON medicines(category);
CREATE INDEX idx_medicines_expiry_date ON medicines(expiry_date);
CREATE INDEX idx_medicines_reorder_level ON medicines(current_stock);

CREATE INDEX idx_sales_date ON sales(sale_date);
CREATE INDEX idx_sales_customer ON sales(customer_name);
CREATE INDEX idx_sales_total ON sales(total_amount);

CREATE INDEX idx_prescriptions_patient ON prescriptions(patient_name);
CREATE INDEX idx_prescriptions_doctor ON prescriptions(doctor_name);
CREATE INDEX idx_prescriptions_date ON prescriptions(created_at);

CREATE INDEX idx_inventory_movements_date ON inventory_movements(created_at);
CREATE INDEX idx_inventory_movements_type ON inventory_movements(movement_type);

CREATE INDEX idx_suppliers_name ON suppliers(name);
CREATE INDEX idx_suppliers_contact ON suppliers(contact_person);
*/