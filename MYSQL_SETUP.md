# MySQL Setup Instructions for Pharmacy Management System

## Prerequisites

1. **Install MySQL Server** (version 8.0+ recommended)
   - Download from: https://dev.mysql.com/downloads/mysql/
   - Or use Docker: `docker run --name mysql-pharmacy -e MYSQL_ROOT_PASSWORD=your_password -p 3306:3306 -d mysql:8.0`

2. **Install MySQL Client** (optional, for command line access)
   - Windows: Download MySQL Workbench or use command line tools
   - Linux: `sudo apt install mysql-client`
   - macOS: `brew install mysql-client`

## Step-by-Step Setup

### 1. Database Setup

**Option A: Using MySQL Command Line**
```bash
# Connect to MySQL
mysql -u root -p

# Run the setup script
source backend/setup_mysql.sql
```

**Option B: Using MySQL Workbench**
- Open MySQL Workbench
- Connect to your MySQL instance
- Open and execute `backend/setup_mysql.sql`

**Option C: Quick Command Line Setup**
```bash
# Create database directly
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS pharmacy_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### 2. Python Dependencies

Install MySQL driver:
```bash
# PyMySQL (Pure Python, easier to install)
pip install PyMySQL==1.1.0

# OR mysqlclient (C-based, faster but requires compilation)
pip install mysqlclient==2.2.0
```

### 3. Environment Configuration

Update your `.env` file:
```env
# For PyMySQL
DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/pharmacy_db

# For mysqlclient
DATABASE_URL=mysql://root:your_password@localhost:3306/pharmacy_db
```

### 4. Database Migration

Run Alembic migrations:
```bash
cd backend
alembic upgrade head
```

## MySQL vs PostgreSQL Differences

### Connection Strings
- **PostgreSQL**: `postgresql://user:pass@host/db`
- **MySQL**: `mysql+pymysql://user:pass@host:3306/db`

### SQL Differences Handled Automatically
- **Auto-increment**: MySQL uses `AUTO_INCREMENT`, PostgreSQL uses `SERIAL`
- **Boolean**: MySQL uses `TINYINT(1)`, PostgreSQL uses `BOOLEAN`
- **Text Types**: MySQL uses `TEXT`/`LONGTEXT`, PostgreSQL uses `TEXT`
- **Datetime**: Both support `DATETIME`/`TIMESTAMP`

### Performance Optimizations for MySQL

1. **Indexing Strategy**:
   - Primary keys are automatically indexed
   - Foreign keys should be indexed
   - Search columns (name, category) are indexed

2. **Connection Pooling**:
   ```python
   # Already configured in database.py
   engine = create_engine(
       DATABASE_URL,
       pool_pre_ping=True,      # Verify connections
       pool_recycle=300,        # Recycle connections every 5 minutes
   )
   ```

3. **MySQL Configuration** (`my.cnf`):
   ```ini
   [mysqld]
   innodb_buffer_pool_size = 1G
   max_connections = 200
   query_cache_size = 64M
   slow_query_log = 1
   ```

## Troubleshooting

### Common Issues

1. **Connection Refused**:
   - Check if MySQL service is running
   - Verify port 3306 is open
   - Check firewall settings

2. **Authentication Error**:
   - Verify username/password in `.env`
   - Check MySQL user privileges
   - For MySQL 8.0+, you might need: `ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'password';`

3. **Character Encoding Issues**:
   - Ensure database charset is `utf8mb4`
   - Check connection parameters in `database.py`

4. **Migration Errors**:
   - Drop and recreate database if needed
   - Check Alembic version compatibility
   - Verify SQLAlchemy MySQL dialect support

### Performance Monitoring

```sql
-- Check slow queries
SELECT * FROM mysql.slow_log ORDER BY start_time DESC LIMIT 10;

-- Monitor connections
SHOW PROCESSLIST;

-- Check table sizes
SELECT 
    table_name AS 'Table',
    ROUND(((data_length + index_length) / 1024 / 1024), 2) AS 'Size (MB)'
FROM information_schema.TABLES 
WHERE table_schema = 'pharmacy_db'
ORDER BY (data_length + index_length) DESC;
```

## Docker MySQL Setup (Optional)

```yaml
# docker-compose.yml addition
services:
  mysql:
    image: mysql:8.0
    container_name: pharmacy-mysql
    environment:
      MYSQL_ROOT_PASSWORD: pharmacy_root_password
      MYSQL_DATABASE: pharmacy_db
      MYSQL_USER: pharmacy_user
      MYSQL_PASSWORD: pharmacy_password
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql
      - ./backend/setup_mysql.sql:/docker-entrypoint-initdb.d/init.sql
    command: --default-authentication-plugin=mysql_native_password

volumes:
  mysql_data:
```

Then update `.env`:
```env
DATABASE_URL=mysql+pymysql://pharmacy_user:pharmacy_password@localhost:3306/pharmacy_db
```