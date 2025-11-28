from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('customer', 'car', 'start_date', 'end_date')
    list_filter = ('start_date', 'end_date')
    search_fields = ('customer__first_name', 'customer__last_name', 'car__plate_number')

