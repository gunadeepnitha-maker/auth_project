from .models import WishlistItem, TestDriveBooking


def showroom_context(request):
    """Provides live wishlist and booking counts across all Guna Cars pages."""
    wishlist_count = 0
    booking_count = 0
    if request.user.is_authenticated:
        try:
            wishlist_count = WishlistItem.objects.filter(user=request.user).count()
            booking_count = TestDriveBooking.objects.filter(
                user=request.user
            ).exclude(status='Cancelled').count()
        except Exception:
            pass
    return {
        'nav_wishlist_count': wishlist_count,
        'nav_booking_count': booking_count,
        'showroom_brand': 'GUNA CARS',
        'showroom_location': 'MG Road – Brigade Road Junction, Bengaluru 560001',
    }
