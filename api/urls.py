from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'trains', views.TrainViewSet, basename='train')
router.register(r'routes', views.RouteViewSet, basename='route')
router.register(r'seats', views.SeatViewSet, basename='seat')

urlpatterns = [
    # User Management
    path('auth/register/', views.register_user, name='register'),
    path('auth/login/', views.login_user, name='login'),
    path('auth/profile/', views.user_profile, name='profile'),
    
    # Train Search & Availability
    path('search/', views.search_trains, name='search_trains'),
    path('routes/<int:route_id>/seats/', views.seat_availability, name='seat_availability'),
    
    # Booking Management
    path('bookings/', views.create_booking, name='create_booking'),
    path('bookings/history/', views.booking_history, name='booking_history'),
    path('bookings/<str:pnr_number>/', views.booking_detail, name='booking_detail'),
    path('bookings/<str:pnr_number>/cancel/', views.cancel_booking, name='cancel_booking'),
    
    # Admin CRUD operations
    path('', include(router.urls)),
]

