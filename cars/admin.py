from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('plate_number', 'brand', 'model', 'year', 'gear', 'rent_per_day', 'availability')
    search_fields = ('plate_number', 'brand', 'model')
    list_filter = ('availability', 'brand', 'gear')
