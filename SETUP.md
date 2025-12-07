# Setup Instructions

## Quick Start Guide

Follow these steps to set up and run the Train Ticket Booking System:

### 1. Prerequisites Installation

**Windows:**
- Install Python 3.8+ from [python.org](https://www.python.org/downloads/)
- Install MySQL from [mysql.com](https://dev.mysql.com/downloads/installer/)
- Install Git (optional)

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv mysql-server mysql-client
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
```

**Mac:**
```bash
brew install python3 mysql
```

### 2. Database Setup

1. Start MySQL service:
   ```bash
   # Windows: MySQL should start automatically
   # Linux:
   sudo systemctl start mysql
   sudo systemctl enable mysql
   ```

2. Login to MySQL:
   ```bash
   mysql -u root -p
   ```

3. Create database:
   ```sql
   CREATE DATABASE trainticket_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   EXIT;
   ```

### 3. Project Setup

1. Navigate to project directory:
   ```bash
   cd trainticket
   ```

2. Create virtual environment:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create `.env` file:
   ```bash
   # Windows
   copy .env.example .env

   # Linux/Mac
   cp .env.example .env
   ```

5. Edit `.env` file with your MySQL credentials:
   ```
   SECRET_KEY=your-secret-key-here-change-in-production
   DEBUG=True
   DB_NAME=trainticket_db
   DB_USER=root
   DB_PASSWORD=your-mysql-password
   DB_HOST=localhost
   DB_PORT=3306
   ```

### 4. Database Migration

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User

```bash
python manage.py createsuperuser
```

Enter username, email, and password when prompted.

### 6. Run Server

```bash
python manage.py runserver
```

Access the application at: `http://127.0.0.1:8000/`

### 7. Access Admin Panel

Navigate to: `http://127.0.0.1:8000/admin/`

Login with your superuser credentials.

## Adding Sample Data

### Option 1: Using Admin Panel

1. Login to admin panel
2. Add trains, routes, and seats manually

### Option 2: Using Django Shell

```bash
python manage.py shell
```

Then run:
```python
from api.models import Train, Route, Seat
from datetime import date, time

# Create a train
train = Train.objects.create(
    train_number="12345",
    train_name="Express Train",
    train_type="Express",
    total_coaches=15
)

# Create a route
route = Route.objects.create(
    train=train,
    source="Mumbai",
    destination="Delhi",
    departure_time=time(8, 0),
    arrival_time=time(20, 0),
    distance_km=1400,
    journey_date=date(2024, 12, 25)
)

# Create seats
Seat.objects.create(
    route=route,
    class_type="First AC",
    total_seats=20,
    available_seats=20,
    fare=3000.00
)

Seat.objects.create(
    route=route,
    class_type="Second AC",
    total_seats=50,
    available_seats=50,
    fare=1500.00
)

Seat.objects.create(
    route=route,
    class_type="Third AC",
    total_seats=100,
    available_seats=100,
    fare=1000.00
)

Seat.objects.create(
    route=route,
    class_type="Sleeper",
    total_seats=150,
    available_seats=150,
    fare=600.00
)

Seat.objects.create(
    route=route,
    class_type="General",
    total_seats=200,
    available_seats=200,
    fare=300.00
)
```

## Testing the API

### Using Postman

1. Import `postman_collection.json` into Postman
2. Set collection variable `base_url` to `http://127.0.0.1:8000`
3. Start with "Register User" or "Login" to get access token
4. Token will be automatically saved in collection variables
5. Test other endpoints

### Using cURL

```bash
# Register
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"test123","password2":"test123"}'

# Login
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"test123"}'

# Search trains (use token from login)
curl -X POST http://127.0.0.1:8000/api/search/ \
  -H "Content-Type: application/json" \
  -d '{"source":"Mumbai","destination":"Delhi","journey_date":"2024-12-25"}'
```

## Troubleshooting

### MySQL Connection Error

**Error:** `django.db.utils.OperationalError: (2003, "Can't connect to MySQL server")`

**Solution:**
- Ensure MySQL service is running
- Check MySQL credentials in `.env`
- Verify database exists

### mysqlclient Installation Error

**Error:** `mysql_config not found`

**Solution (Linux):**
```bash
sudo apt-get install python3-dev default-libmysqlclient-dev
pip install mysqlclient
```

**Alternative (Windows):**
- Use PyMySQL instead:
```bash
pip install PyMySQL
```

Then add to `trainticket/__init__.py`:
```python
import pymysql
pymysql.install_as_MySQLdb()
```

### Migration Errors

**Error:** `No changes detected`

**Solution:**
```bash
python manage.py makemigrations api
python manage.py migrate
```

### Static Files Not Loading

**Solution:**
```bash
python manage.py collectstatic
```

### Port Already in Use

**Error:** `That port is already in use`

**Solution:**
```bash
python manage.py runserver 8001
```

## Production Deployment Notes

1. Set `DEBUG=False` in `.env`
2. Generate a strong `SECRET_KEY`
3. Configure proper `ALLOWED_HOSTS`
4. Set up proper CORS settings
5. Use a production database
6. Set up static file serving (nginx/Apache)
7. Use environment variables for all secrets
8. Enable HTTPS
9. Set up proper logging
10. Use a production WSGI server (gunicorn/uWSGI)

## Next Steps

1. Add more trains and routes via admin panel
2. Test the booking flow
3. Customize the UI if needed
4. Add additional features as required

---

For more details, see `README.md`

