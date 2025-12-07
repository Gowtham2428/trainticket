# Train Ticket Booking System

A complete full-stack Train Ticket Booking System built with Django REST Framework and Bootstrap.

## 🚀 Features

- **User Management**: Registration, Login, Profile Management with JWT Authentication
- **Train Management**: Admin can add, update, and manage trains and routes
- **Search & View Trains**: Search trains by source, destination, and date
- **Ticket Booking**: Book seats with dynamic seat availability
- **Booking Management**: View booking history and cancel tickets
- **RESTful APIs**: Complete REST API with JSON responses

## 📋 Tech Stack

### Backend
- Python 3.8+
- Django 4.2.7
- Django REST Framework 3.14.0
- MySQL
- JWT Authentication (djangorestframework-simplejwt)

### Frontend
- HTML5
- CSS3
- JavaScript (ES6+)
- Bootstrap 5.3.0

## 🗄️ Database Schema

The system uses the following MySQL tables:

1. **Users** - Custom user model with additional fields
2. **Trains** - Train information (number, name, type, coaches)
3. **Routes** - Train routes (source, destination, timings, date)
4. **Seats** - Seat availability by class (First AC, Second AC, Third AC, Sleeper, General)
5. **Bookings** - Ticket bookings with PNR numbers
6. **Payment** - Payment information (optional)

## 📦 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd trainticket
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MySQL Database

1. Create a MySQL database:

```sql
CREATE DATABASE trainticket_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Create a `.env` file in the project root:

```bash
cp .env.example .env
```

3. Edit `.env` with your MySQL credentials:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=trainticket_db
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
```

### Step 5: Configure MySQL Client

If you encounter issues with `mysqlclient`, you may need to install MySQL development libraries:

**Windows:**
- Download MySQL Connector/C from MySQL website
- Or use PyMySQL by modifying settings.py

**Linux:**
```bash
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
```

**Mac:**
```bash
brew install mysql-client
```

### Step 6: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin user.

### Step 8: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register a new user
- `POST /api/auth/login/` - Login user (returns JWT tokens)
- `GET /api/auth/profile/` - Get user profile (requires authentication)
- `PUT /api/auth/profile/` - Update user profile (requires authentication)

### Train Search
- `POST /api/search/` - Search trains by source, destination, and date
- `GET /api/routes/<route_id>/seats/` - Get seat availability for a route

### Booking Management
- `POST /api/bookings/` - Create a new booking (requires authentication)
- `GET /api/bookings/history/` - Get booking history (requires authentication)
- `GET /api/bookings/<pnr_number>/` - Get booking details by PNR (requires authentication)
- `PUT /api/bookings/<pnr_number>/cancel/` - Cancel a booking (requires authentication)

### Admin Operations (Admin only)
- `GET /api/trains/` - List all trains
- `POST /api/trains/` - Create a new train
- `GET /api/trains/<id>/` - Get train details
- `PUT /api/trains/<id>/` - Update train
- `DELETE /api/trains/<id>/` - Delete train

Similar endpoints available for:
- `/api/routes/` - Route management
- `/api/seats/` - Seat management

## 📝 API Usage Examples

### Register User

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepassword123",
    "password2": "securepassword123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Login

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "securepassword123"
  }'
```

### Search Trains

```bash
curl -X POST http://127.0.0.1:8000/api/search/ \
  -H "Content-Type: application/json" \
  -d '{
    "source": "Mumbai",
    "destination": "Delhi",
    "journey_date": "2024-12-25"
  }'
```

### Create Booking (with JWT token)

```bash
curl -X POST http://127.0.0.1:8000/api/bookings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "route": 1,
    "seat": 1,
    "passenger_name": "John Doe",
    "passenger_age": 30,
    "passenger_gender": "Male",
    "number_of_seats": 2,
    "journey_date": "2024-12-25"
  }'
```

## 🎨 Frontend Pages

- `/` - Home page with quick search
- `/login` - User login
- `/register` - User registration
- `/search` - Search trains
- `/booking` - Book tickets
- `/confirmation` - Booking confirmation
- `/history` - View booking history

## 🧪 Testing with Postman

Import the `postman_collection.json` file into Postman to test all API endpoints.

1. Open Postman
2. Click "Import"
3. Select `postman_collection.json`
4. Update the collection variables if needed
5. Start testing!

## 👤 Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to:
- Manage trains
- Manage routes
- Manage seats
- View all bookings
- Manage users

## 🔒 Security Notes

- Change `SECRET_KEY` in production
- Set `DEBUG=False` in production
- Use environment variables for sensitive data
- Implement proper CORS settings for production
- Use HTTPS in production

## 📁 Project Structure

```
trainticket/
├── api/                    # Main API app
│   ├── models.py          # Database models
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── urls.py            # API URL routing
│   └── admin.py           # Admin configuration
├── trainticket/           # Django project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── templates/             # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── search.html
│   ├── booking.html
│   ├── confirmation.html
│   └── history.html
├── static/                # Static files
│   └── js/
│       └── api.js         # API integration JavaScript
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
└── postman_collection.json
```

## 🐛 Troubleshooting

### MySQL Connection Issues

If you encounter MySQL connection errors:
1. Verify MySQL is running
2. Check database credentials in `.env`
3. Ensure database exists
4. Check MySQL user permissions

### Import Errors

If you get import errors:
1. Ensure virtual environment is activated
2. Run `pip install -r requirements.txt` again
3. Check Python version (should be 3.8+)

### Static Files Not Loading

Run:
```bash
python manage.py collectstatic
```

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Development

For development:
1. Make changes to models
2. Run `python manage.py makemigrations`
3. Run `python manage.py migrate`
4. Test your changes
5. Update API documentation if needed

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues and questions, please open an issue on the repository.

---

**Happy Booking! 🚂**

