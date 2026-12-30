from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.http import url_has_allowed_host_and_scheme

from showroom.models import WishlistItem, TestDriveBooking, Floor


def _get_safe_next(request):
    next_url = request.POST.get('next') or request.GET.get('next') or ''
    if next_url and url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return next_url
    return None


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    next_url = _get_safe_next(request)

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        email = (request.POST.get('email') or '').strip()
        password = request.POST.get('password') or ''
        confirm_password = request.POST.get('confirm_password') or ''

        if not username or not email or not password:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'accounts/register.html', {'next': next_url or ''})

        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters long.')
            return render(request, 'accounts/register.html', {'next': next_url or ''})

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'accounts/register.html', {'next': next_url or ''})

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'accounts/register.html', {'next': next_url or ''})

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email is already registered.')
            return render(request, 'accounts/register.html', {'next': next_url or ''})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Welcome to Guna Cars! Your account is ready — please sign in.')
        if next_url:
            return redirect(f"/login/?next={next_url}")
        return redirect('login')

    return render(request, 'accounts/register.html', {'next': next_url or ''})


def login_view(request):
    if request.user.is_authenticated:
        return redirect(_get_safe_next(request) or 'dashboard')

    next_url = _get_safe_next(request)

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        password = request.POST.get('password') or ''

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back to Guna Cars, {user.username}.')
            return redirect(next_url or 'dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'accounts/login.html', {'next': next_url or ''})

    return render(request, 'accounts/login.html', {'next': next_url or ''})


@login_required(login_url='login')
def dashboard_view(request):
    wishlist_items = WishlistItem.objects.filter(user=request.user).select_related('car', 'car__floor')
    bookings = TestDriveBooking.objects.filter(user=request.user).select_related('car', 'car__floor')
    active_bookings = bookings.exclude(status='Cancelled')
    floors = Floor.objects.prefetch_related('cars').all()

    return render(request, 'accounts/dashboard.html', {
        'wishlist_items': wishlist_items,
        'bookings': bookings,
        'active_booking_count': active_bookings.count(),
        'floors': floors,
    })


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been signed out from Guna Cars.')
    return redirect('showroom:home')
