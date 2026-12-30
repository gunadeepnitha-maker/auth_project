from django.urls import path
from . import views

app_name = 'showroom'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('showroom/', views.catalog_view, name='catalog'),
    path('floor/<int:floor_number>/', views.floor_view, name='floor'),
    path('car/<slug:slug>/', views.car_detail_view, name='car_detail'),
    path('car/<slug:slug>/wishlist/', views.toggle_wishlist_view, name='toggle_wishlist'),
    path('car/<slug:slug>/book/', views.book_test_drive_view, name='book_test_drive'),
    path('compare/', views.compare_view, name='compare'),
    path('location/', views.location_view, name='location'),
    path('wishlist/', views.wishlist_view, name='wishlist'),
    path('bookings/', views.bookings_view, name='bookings'),
    path('bookings/<int:booking_id>/cancel/', views.cancel_booking_view, name='cancel_booking'),
]
