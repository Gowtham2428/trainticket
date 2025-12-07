from django.db import models
from django.contrib.auth.models import AbstractUser
import random
import string


class User(AbstractUser):
    """
    Custom User model extending AbstractUser
    """
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    is_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username


class Train(models.Model):
    """
    Train model to store train information
    """
    TRAIN_TYPES = [
        ('Express', 'Express'),
        ('Superfast', 'Superfast'),
        ('Rajdhani', 'Rajdhani'),
        ('Shatabdi', 'Shatabdi'),
        ('Local', 'Local'),
    ]

    train_number = models.CharField(max_length=20, unique=True)
    train_name = models.CharField(max_length=200)
    train_type = models.CharField(max_length=20, choices=TRAIN_TYPES)
    total_coaches = models.IntegerField(default=10)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.train_name} ({self.train_number})"


class Route(models.Model):
    """
    Route model to store train routes
    """
    train = models.ForeignKey(Train, on_delete=models.CASCADE, related_name='routes')
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    distance_km = models.IntegerField()
    journey_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['train', 'source', 'destination', 'journey_date']

    def __str__(self):
        return f"{self.train.train_name} - {self.source} to {self.destination}"


class Seat(models.Model):
    """
    Seat model to manage seat availability
    """
    CLASS_TYPES = [
        ('First AC', 'First AC'),
        ('Second AC', 'Second AC'),
        ('Third AC', 'Third AC'),
        ('Sleeper', 'Sleeper'),
        ('General', 'General'),
    ]

    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='seats')
    class_type = models.CharField(max_length=20, choices=CLASS_TYPES)
    total_seats = models.IntegerField(default=50)
    available_seats = models.IntegerField(default=50)
    fare = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['route', 'class_type']

    def __str__(self):
        return f"{self.route} - {self.class_type}"


def generate_pnr():
    """Generate unique PNR number"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))


class Booking(models.Model):
    """
    Booking model to store ticket bookings
    """
    STATUS_CHOICES = [
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Pending', 'Pending'),
    ]

    pnr_number = models.CharField(max_length=10, unique=True, default=generate_pnr)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='bookings')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name='bookings')
    passenger_name = models.CharField(max_length=200)
    passenger_age = models.IntegerField()
    passenger_gender = models.CharField(max_length=10)
    number_of_seats = models.IntegerField(default=1)
    total_fare = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmed')
    booking_date = models.DateTimeField(auto_now_add=True)
    journey_date = models.DateField()

    def __str__(self):
        return f"PNR: {self.pnr_number} - {self.user.username}"

    def save(self, *args, **kwargs):
        if not self.pnr_number:
            self.pnr_number = generate_pnr()
        super().save(*args, **kwargs)


class Payment(models.Model):
    """
    Payment model to store payment information
    """
    PAYMENT_STATUS = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Failed', 'Failed'),
        ('Refunded', 'Refunded'),
    ]

    PAYMENT_METHODS = [
        ('Credit Card', 'Credit Card'),
        ('Debit Card', 'Debit Card'),
        ('UPI', 'UPI'),
        ('Net Banking', 'Net Banking'),
        ('Wallet', 'Wallet'),
    ]

    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='Pending')
    transaction_id = models.CharField(max_length=100, unique=True, blank=True, null=True)
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for {self.booking.pnr_number} - {self.payment_status}"

