from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, Train, Route, Seat, Booking, Payment


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration
    """
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2', 'first_name', 'last_name', 'phone', 'address', 'date_of_birth')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for user profile
    """
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'phone', 'address', 'date_of_birth', 'is_admin')
        read_only_fields = ('id', 'username', 'is_admin')


class TrainSerializer(serializers.ModelSerializer):
    """
    Serializer for Train model
    """
    class Meta:
        model = Train
        fields = '__all__'


class RouteSerializer(serializers.ModelSerializer):
    """
    Serializer for Route model
    """
    train_name = serializers.CharField(source='train.train_name', read_only=True)
    train_number = serializers.CharField(source='train.train_number', read_only=True)
    train_type = serializers.CharField(source='train.train_type', read_only=True)

    class Meta:
        model = Route
        fields = '__all__'


class SeatSerializer(serializers.ModelSerializer):
    """
    Serializer for Seat model
    """
    route_info = RouteSerializer(source='route', read_only=True)

    class Meta:
        model = Seat
        fields = '__all__'


class SeatAvailabilitySerializer(serializers.ModelSerializer):
    """
    Serializer for seat availability display
    """
    route_info = RouteSerializer(source='route', read_only=True)

    class Meta:
        model = Seat
        fields = ('id', 'class_type', 'total_seats', 'available_seats', 'fare', 'route_info')


class BookingSerializer(serializers.ModelSerializer):
    """
    Serializer for Booking model
    """
    user_username = serializers.CharField(source='user.username', read_only=True)
    route_info = RouteSerializer(source='route', read_only=True)
    seat_info = serializers.CharField(source='seat.class_type', read_only=True)

    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ('pnr_number', 'user', 'total_fare', 'booking_date')


class BookingCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating bookings
    """
    class Meta:
        model = Booking
        fields = ('route', 'seat', 'passenger_name', 'passenger_age', 'passenger_gender', 'number_of_seats', 'journey_date')

    def validate(self, attrs):
        seat = attrs['seat']
        number_of_seats = attrs.get('number_of_seats', 1)

        if seat.available_seats < number_of_seats:
            raise serializers.ValidationError(
                f"Only {seat.available_seats} seats available in {seat.class_type}"
            )
        return attrs

    def create(self, validated_data):
        user = self.context['request'].user
        seat = validated_data['seat']
        number_of_seats = validated_data.get('number_of_seats', 1)
        
        # Calculate total fare
        total_fare = seat.fare * number_of_seats

        # Create booking
        booking = Booking.objects.create(
            user=user,
            total_fare=total_fare,
            **validated_data
        )

        # Update seat availability
        seat.available_seats -= number_of_seats
        seat.save()

        return booking


class PaymentSerializer(serializers.ModelSerializer):
    """
    Serializer for Payment model
    """
    booking_pnr = serializers.CharField(source='booking.pnr_number', read_only=True)

    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ('payment_date',)


class TrainSearchSerializer(serializers.Serializer):
    """
    Serializer for train search parameters
    """
    source = serializers.CharField(required=True)
    destination = serializers.CharField(required=True)
    journey_date = serializers.DateField(required=True)

