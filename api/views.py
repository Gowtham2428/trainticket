from rest_framework import status, generics, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.db.models import Q
from .models import User, Train, Route, Seat, Booking, Payment
from .serializers import (
    UserRegistrationSerializer, UserProfileSerializer,
    TrainSerializer, RouteSerializer, SeatSerializer,
    SeatAvailabilitySerializer, BookingSerializer, BookingCreateSerializer,
    PaymentSerializer, TrainSearchSerializer
)


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new user
    """
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'User registered successfully',
            'user': UserProfileSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """
    Login user and return JWT tokens
    """
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {'error': 'Username and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'Login successful',
            'user': UserProfileSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_200_OK)
    return Response(
        {'error': 'Invalid credentials'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    """
    Get or update user profile
    """
    if request.method == 'GET':
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = UserProfileSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Train Management Views (Admin only)
class TrainViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Train CRUD operations (Admin only)
    """
    queryset = Train.objects.all()
    serializer_class = TrainSerializer
    permission_classes = [IsAdminUser]


class RouteViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Route CRUD operations (Admin only)
    """
    queryset = Route.objects.all()
    serializer_class = RouteSerializer
    permission_classes = [IsAdminUser]


class SeatViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Seat CRUD operations (Admin only)
    """
    queryset = Seat.objects.all()
    serializer_class = SeatSerializer
    permission_classes = [IsAdminUser]


# Public API Views
@api_view(['POST'])
@permission_classes([AllowAny])
def search_trains(request):
    """
    Search trains by source, destination, and date
    """
    serializer = TrainSearchSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    source = serializer.validated_data['source']
    destination = serializer.validated_data['destination']
    journey_date = serializer.validated_data['journey_date']

    # Find routes matching the search criteria
    routes = Route.objects.filter(
        source__icontains=source,
        destination__icontains=destination,
        journey_date=journey_date,
        is_active=True
    ).select_related('train')

    # Get seats for each route
    results = []
    for route in routes:
        seats = Seat.objects.filter(route=route, available_seats__gt=0)
        seat_data = SeatAvailabilitySerializer(seats, many=True).data
        
        results.append({
            'route': RouteSerializer(route).data,
            'seats': seat_data
        })

    return Response({
        'count': len(results),
        'results': results
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def seat_availability(request, route_id):
    """
    Get seat availability for a specific route
    """
    try:
        route = Route.objects.get(id=route_id, is_active=True)
        seats = Seat.objects.filter(route=route)
        serializer = SeatAvailabilitySerializer(seats, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Route.DoesNotExist:
        return Response(
            {'error': 'Route not found'},
            status=status.HTTP_404_NOT_FOUND
        )


# Booking Views
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_booking(request):
    """
    Create a new booking
    """
    serializer = BookingCreateSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        booking = serializer.save()
        
        # Create payment record (optional)
        payment = Payment.objects.create(
            booking=booking,
            amount=booking.total_fare,
            payment_method=request.data.get('payment_method', 'Credit Card'),
            payment_status='Completed',
            transaction_id=f"TXN{booking.pnr_number}"
        )

        response_serializer = BookingSerializer(booking)
        return Response({
            'message': 'Booking confirmed successfully',
            'booking': response_serializer.data,
            'payment': PaymentSerializer(payment).data
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def booking_history(request):
    """
    Get booking history for the authenticated user
    """
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    serializer = BookingSerializer(bookings, many=True)
    return Response({
        'count': len(serializer.data),
        'bookings': serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def booking_detail(request, pnr_number):
    """
    Get booking details by PNR number
    """
    try:
        booking = Booking.objects.get(pnr_number=pnr_number, user=request.user)
        serializer = BookingSerializer(booking)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Booking not found'},
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def cancel_booking(request, pnr_number):
    """
    Cancel a booking and restore seat availability
    """
    try:
        booking = Booking.objects.get(pnr_number=pnr_number, user=request.user)
        
        if booking.status == 'Cancelled':
            return Response(
                {'error': 'Booking is already cancelled'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Restore seat availability
        seat = booking.seat
        seat.available_seats += booking.number_of_seats
        seat.save()

        # Update booking status
        booking.status = 'Cancelled'
        booking.save()

        # Update payment status if exists
        if hasattr(booking, 'payment'):
            booking.payment.payment_status = 'Refunded'
            booking.payment.save()

        serializer = BookingSerializer(booking)
        return Response({
            'message': 'Booking cancelled successfully',
            'booking': serializer.data
        }, status=status.HTTP_200_OK)
    
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Booking not found'},
            status=status.HTTP_404_NOT_FOUND
        )

