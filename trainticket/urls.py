"""
URL configuration for trainticket project.
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='login'),
    path('register/', TemplateView.as_view(template_name='register.html'), name='register'),
    path('search/', TemplateView.as_view(template_name='search.html'), name='search'),
    path('results/', TemplateView.as_view(template_name='results.html'), name='results'),
    path('booking/', TemplateView.as_view(template_name='booking.html'), name='booking'),
    path('confirmation/', TemplateView.as_view(template_name='confirmation.html'), name='confirmation'),
    path('history/', TemplateView.as_view(template_name='history.html'), name='history'),
]

