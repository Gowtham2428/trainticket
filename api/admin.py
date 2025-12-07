from django.contrib import admin
from .models import User, Train, Route, Seat, Booking, Payment

# Register your models here.
admin.site.register(User)
admin.site.register(Train)
admin.site.register(Route)
admin.site.register(Seat)
admin.site.register(Booking)
admin.site.register(Payment)

