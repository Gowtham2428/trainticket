# Database Schema Documentation

## Overview

The Train Ticket Booking System uses MySQL database with the following tables and relationships.

## Tables

### 1. Users (Custom User Model)

Extends Django's AbstractUser model.

**Fields:**
- `id` (Primary Key, Auto)
- `username` (String, Unique, Required)
- `email` (String, Unique, Required)
- `password` (String, Hashed, Required)
- `first_name` (String, Optional)
- `last_name` (String, Optional)
- `phone` (String, Optional)
- `address` (Text, Optional)
- `date_of_birth` (Date, Optional)
- `is_admin` (Boolean, Default: False)
- `is_active` (Boolean, Default: True)
- `is_staff` (Boolean, Default: False)
- `is_superuser` (Boolean, Default: False)
- `date_joined` (DateTime, Auto)
- `last_login` (DateTime, Optional)
- `created_at` (DateTime, Auto)
- `updated_at` (DateTime, Auto)

**Indexes:**
- Primary Key: `id`
- Unique: `username`, `email`

---

### 2. Trains

Stores train information.

**Fields:**
- `id` (Primary Key, Auto)
- `train_number` (String, Unique, Required)
- `train_name` (String, Required)
- `train_type` (String, Choices: Express, Superfast, Rajdhani, Shatabdi, Local)
- `total_coaches` (Integer, Default: 10)
- `is_active` (Boolean, Default: True)
- `created_at` (DateTime, Auto)
- `updated_at` (DateTime, Auto)

**Indexes:**
- Primary Key: `id`
- Unique: `train_number`

**Relationships:**
- One-to-Many with Routes

---

### 3. Routes

Stores train route information.

**Fields:**
- `id` (Primary Key, Auto)
- `train_id` (Foreign Key → Trains, Required)
- `source` (String, Required)
- `destination` (String, Required)
- `departure_time` (Time, Required)
- `arrival_time` (Time, Required)
- `distance_km` (Integer, Required)
- `journey_date` (Date, Required)
- `is_active` (Boolean, Default: True)
- `created_at` (DateTime, Auto)
- `updated_at` (DateTime, Auto)

**Indexes:**
- Primary Key: `id`
- Foreign Key: `train_id` → `Trains.id`
- Unique Constraint: (`train_id`, `source`, `destination`, `journey_date`)

**Relationships:**
- Many-to-One with Trains
- One-to-Many with Seats
- One-to-Many with Bookings

---

### 4. Seats

Manages seat availability by class for each route.

**Fields:**
- `id` (Primary Key, Auto)
- `route_id` (Foreign Key → Routes, Required)
- `class_type` (String, Choices: First AC, Second AC, Third AC, Sleeper, General)
- `total_seats` (Integer, Default: 50)
- `available_seats` (Integer, Default: 50)
- `fare` (Decimal(10,2), Required)
- `created_at` (DateTime, Auto)
- `updated_at` (DateTime, Auto)

**Indexes:**
- Primary Key: `id`
- Foreign Key: `route_id` → `Routes.id`
- Unique Constraint: (`route_id`, `class_type`)

**Relationships:**
- Many-to-One with Routes
- One-to-Many with Bookings

---

### 5. Bookings

Stores ticket booking information.

**Fields:**
- `id` (Primary Key, Auto)
- `pnr_number` (String, Unique, Auto-generated, Required)
- `user_id` (Foreign Key → Users, Required)
- `route_id` (Foreign Key → Routes, Required)
- `seat_id` (Foreign Key → Seats, Required)
- `passenger_name` (String, Required)
- `passenger_age` (Integer, Required)
- `passenger_gender` (String, Required)
- `number_of_seats` (Integer, Default: 1)
- `total_fare` (Decimal(10,2), Required)
- `status` (String, Choices: Confirmed, Cancelled, Pending, Default: Confirmed)
- `booking_date` (DateTime, Auto)
- `journey_date` (Date, Required)

**Indexes:**
- Primary Key: `id`
- Unique: `pnr_number`
- Foreign Keys: `user_id` → `Users.id`, `route_id` → `Routes.id`, `seat_id` → `Seats.id`

**Relationships:**
- Many-to-One with Users
- Many-to-One with Routes
- Many-to-One with Seats
- One-to-One with Payment

**PNR Generation:**
- Auto-generated 10-character alphanumeric string (e.g., "ABC123XYZ9")

---

### 6. Payment

Stores payment information for bookings (Optional).

**Fields:**
- `id` (Primary Key, Auto)
- `booking_id` (Foreign Key → Bookings, Unique, Required)
- `amount` (Decimal(10,2), Required)
- `payment_method` (String, Choices: Credit Card, Debit Card, UPI, Net Banking, Wallet)
- `payment_status` (String, Choices: Pending, Completed, Failed, Refunded, Default: Pending)
- `transaction_id` (String, Unique, Optional)
- `payment_date` (DateTime, Auto)

**Indexes:**
- Primary Key: `id`
- Foreign Key: `booking_id` → `Bookings.id` (One-to-One)
- Unique: `transaction_id`

**Relationships:**
- One-to-One with Bookings

---

## Entity Relationship Diagram (ERD)

```
Users (1) ────────< (Many) Bookings
                          │
                          │ (Many-to-One)
                          │
Routes (1) ────────< (Many) Bookings
    │                      │
    │                      │ (Many-to-One)
    │                      │
    │                  Seats (1) ────────< (Many) Bookings
    │                      │
    │                      │ (One-to-One)
    │                      │
    │                  Payment (1) ────────< (1) Bookings
    │
Trains (1) ────────< (Many) Routes
```

## Foreign Key Relationships

1. **Routes → Trains**: Many routes belong to one train
2. **Seats → Routes**: Many seat classes belong to one route
3. **Bookings → Users**: Many bookings belong to one user
4. **Bookings → Routes**: Many bookings belong to one route
5. **Bookings → Seats**: Many bookings belong to one seat class
6. **Payment → Bookings**: One payment belongs to one booking (One-to-One)

## Database Constraints

### Unique Constraints
- `Users.username` - Unique
- `Users.email` - Unique
- `Trains.train_number` - Unique
- `Routes(train, source, destination, journey_date)` - Unique combination
- `Seats(route, class_type)` - Unique combination
- `Bookings.pnr_number` - Unique
- `Payment.transaction_id` - Unique (if provided)
- `Payment.booking_id` - Unique (One-to-One)

### Foreign Key Constraints
- All foreign keys have `ON DELETE CASCADE` to maintain referential integrity

## Sample Queries

### Get all trains with routes
```sql
SELECT t.train_number, t.train_name, r.source, r.destination, r.departure_time, r.arrival_time
FROM Trains t
JOIN Routes r ON t.id = r.train_id
WHERE r.is_active = 1;
```

### Get seat availability for a route
```sql
SELECT s.class_type, s.available_seats, s.fare
FROM Seats s
WHERE s.route_id = 1 AND s.available_seats > 0;
```

### Get user bookings
```sql
SELECT b.pnr_number, b.passenger_name, r.source, r.destination, b.status, b.total_fare
FROM Bookings b
JOIN Routes r ON b.route_id = r.id
WHERE b.user_id = 1
ORDER BY b.booking_date DESC;
```

### Get booking with payment details
```sql
SELECT b.pnr_number, b.total_fare, p.payment_method, p.payment_status, p.transaction_id
FROM Bookings b
LEFT JOIN Payment p ON b.id = p.booking_id
WHERE b.pnr_number = 'ABC123XYZ9';
```

## Indexes for Performance

Recommended indexes (some are automatically created by Django):

1. `Users.username` - Unique index
2. `Users.email` - Unique index
3. `Trains.train_number` - Unique index
4. `Routes.journey_date` - Index for date-based searches
5. `Routes.source` - Index for search queries
6. `Routes.destination` - Index for search queries
7. `Bookings.pnr_number` - Unique index
8. `Bookings.user_id` - Index for user booking queries
9. `Bookings.journey_date` - Index for date-based queries
10. `Seats.route_id` - Index for route-based queries

---

**Note:** This schema is automatically created when you run Django migrations. No manual SQL creation is required.

