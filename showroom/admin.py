from django.contrib import admin
from .models import Floor, Car, WishlistItem, TestDriveBooking


@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'wing_label', 'bay_prefix', 'area_sqft', 'theme')
    ordering = ('number',)


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('bay_code', 'brand', 'name', 'floor', 'fuel_type', 'body_type', 'ex_showroom_price', 'is_featured', 'is_in_stock')
    list_filter = ('floor', 'fuel_type', 'body_type', 'is_featured', 'is_in_stock')
    search_fields = ('brand', 'name', 'variant', 'bay_code')
    prepopulated_fields = {'slug': ('brand', 'name')}


@admin.register(WishlistItem)
class WishlistItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'car', 'created_at')
    search_fields = ('user__username', 'car__name')


@admin.register(TestDriveBooking)
class TestDriveBookingAdmin(admin.ModelAdmin):
    list_display = ('booking_ref', 'user', 'car', 'preferred_date', 'preferred_slot', 'rto_code', 'status')
    list_filter = ('status', 'rto_code', 'preferred_date')
    search_fields = ('booking_ref', 'user__username', 'car__name', 'phone')
