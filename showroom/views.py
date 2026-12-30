import random
import string
from datetime import date, timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import Car, Floor, TestDriveBooking, WishlistItem


def _user_wishlist_ids(user):
    if not user.is_authenticated:
        return set()
    return set(WishlistItem.objects.filter(user=user).values_list('car_id', flat=True))


def home_view(request):
    floors = list(Floor.objects.prefetch_related('cars').all())
    featured_cars = Car.objects.filter(is_featured=True).select_related('floor')[:6]
    all_cars_count = Car.objects.count()
    ev_hybrid_count = Car.objects.filter(fuel_type__in=['Electric', 'Strong Hybrid']).count()
    wishlist_ids = _user_wishlist_ids(request.user)

    return render(request, 'showroom/home.html', {
        'floors': floors,
        'featured_cars': featured_cars,
        'all_cars_count': all_cars_count,
        'ev_hybrid_count': ev_hybrid_count,
        'wishlist_ids': wishlist_ids,
    })


def catalog_view(request):
    floors = Floor.objects.prefetch_related('cars').all()
    cars = Car.objects.select_related('floor').all()

    floor_param = request.GET.get('floor', '').strip()
    fuel_param = request.GET.get('fuel', '').strip()
    body_param = request.GET.get('body', '').strip()
    budget_param = request.GET.get('budget', '').strip()
    query = request.GET.get('q', '').strip()
    sort_param = request.GET.get('sort', 'floor').strip()

    if floor_param in {'1', '2', '3'}:
        cars = cars.filter(floor__number=int(floor_param))
    if fuel_param:
        cars = cars.filter(fuel_type=fuel_param)
    if body_param:
        cars = cars.filter(body_type=body_param)
    if budget_param == 'under15':
        cars = cars.filter(ex_showroom_price__lte=1500000)
    elif budget_param == '15to25':
        cars = cars.filter(ex_showroom_price__gt=1500000, ex_showroom_price__lte=2500000)
    elif budget_param == 'above25':
        cars = cars.filter(ex_showroom_price__gt=2500000)
    if query:
        cars = cars.filter(
            Q(brand__icontains=query)
            | Q(name__icontains=query)
            | Q(variant__icontains=query)
            | Q(body_type__icontains=query)
            | Q(fuel_type__icontains=query)
            | Q(bay_code__icontains=query)
        )

    if sort_param == 'price_asc':
        cars = cars.order_by('ex_showroom_price')
    elif sort_param == 'price_desc':
        cars = cars.order_by('-ex_showroom_price')
    elif sort_param == 'name':
        cars = cars.order_by('brand', 'name')
    else:
        cars = cars.order_by('floor__number', 'bay_code')

    fuel_choices = [c[0] for c in Car.FUEL_CHOICES if c[0] != 'CNG']
    body_choices = sorted(set(Car.objects.values_list('body_type', flat=True)))

    active_floor = None
    if floor_param in {'1', '2', '3'}:
        active_floor = Floor.objects.filter(number=int(floor_param)).first()

    return render(request, 'showroom/catalog.html', {
        'floors': floors,
        'cars': cars,
        'active_floor': active_floor,
        'fuel_choices': fuel_choices,
        'body_choices': body_choices,
        'wishlist_ids': _user_wishlist_ids(request.user),
        'filters': {
            'floor': floor_param,
            'fuel': fuel_param,
            'body': body_param,
            'budget': budget_param,
            'q': query,
            'sort': sort_param,
        },
    })


def floor_view(request, floor_number):
    floor = get_object_or_404(Floor, number=floor_number)
    floors = Floor.objects.prefetch_related('cars').all()
    cars = floor.cars.select_related('floor').all()
    return render(request, 'showroom/floor.html', {
        'floor': floor,
        'floors': floors,
        'cars': cars,
        'wishlist_ids': _user_wishlist_ids(request.user),
    })


def car_detail_view(request, slug):
    car = get_object_or_404(Car.objects.select_related('floor'), slug=slug)
    related_cars = (
        Car.objects.filter(floor=car.floor)
        .exclude(id=car.id)
        .select_related('floor')[:3]
    )
    is_wishlisted = False
    existing_booking = None
    if request.user.is_authenticated:
        is_wishlisted = WishlistItem.objects.filter(user=request.user, car=car).exists()
        existing_booking = (
            TestDriveBooking.objects.filter(user=request.user, car=car)
            .exclude(status='Cancelled')
            .first()
        )

    on_road_ka01 = car.estimate_on_road_ka('KA-01')
    min_date = (date.today() + timedelta(days=1)).isoformat()

    return render(request, 'showroom/car_detail.html', {
        'car': car,
        'related_cars': related_cars,
        'is_wishlisted': is_wishlisted,
        'existing_booking': existing_booking,
        'on_road': on_road_ka01,
        'slot_choices': TestDriveBooking.SLOT_CHOICES,
        'rto_choices': TestDriveBooking.RTO_CHOICES,
        'min_date': min_date,
        'wishlist_ids': _user_wishlist_ids(request.user),
    })


@login_required(login_url='login')
def toggle_wishlist_view(request, slug):
    car = get_object_or_404(Car, slug=slug)
    item, created = WishlistItem.objects.get_or_create(user=request.user, car=car)
    if created:
        messages.success(request, f'{car.full_name} added to your Guna Cars shortlist.')
    else:
        item.delete()
        messages.info(request, f'{car.full_name} removed from your shortlist.')

    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER')
    if next_url:
        return redirect(next_url)
    return redirect('showroom:car_detail', slug=car.slug)


@login_required(login_url='login')
def book_test_drive_view(request, slug):
    car = get_object_or_404(Car, slug=slug)
    if request.method != 'POST':
        return redirect('showroom:car_detail', slug=car.slug)

    preferred_date_raw = (request.POST.get('preferred_date') or '').strip()
    preferred_slot = (request.POST.get('preferred_slot') or '').strip()
    phone = (request.POST.get('phone') or '').strip()
    rto_code = (request.POST.get('rto_code') or 'KA-01').strip()
    notes = (request.POST.get('notes') or '').strip()

    if not preferred_date_raw or not preferred_slot or not phone:
        messages.error(request, 'Please select a date, time slot, and contact phone number.')
        return redirect('showroom:car_detail', slug=car.slug)

    try:
        preferred_date = date.fromisoformat(preferred_date_raw)
    except ValueError:
        messages.error(request, 'Please choose a valid date for your test drive.')
        return redirect('showroom:car_detail', slug=car.slug)

    valid_slots = {s[0] for s in TestDriveBooking.SLOT_CHOICES}
    if preferred_slot not in valid_slots:
        preferred_slot = TestDriveBooking.SLOT_CHOICES[0][0]

    valid_rtos = {r[0] for r in TestDriveBooking.RTO_CHOICES}
    if rto_code not in valid_rtos:
        rto_code = 'KA-01'

    code_suffix = ''.join(random.choices(string.digits, k=4))
    booking_ref = f"GC-BLR-{code_suffix}"
    while TestDriveBooking.objects.filter(booking_ref=booking_ref).exists():
        code_suffix = ''.join(random.choices(string.digits, k=4))
        booking_ref = f"GC-BLR-{code_suffix}"

    TestDriveBooking.objects.create(
        user=request.user,
        car=car,
        preferred_date=preferred_date,
        preferred_slot=preferred_slot,
        phone=phone,
        rto_code=rto_code,
        notes=notes,
        status='Confirmed',
        booking_ref=booking_ref,
    )
    messages.success(
        request,
        f'Test drive confirmed! Ref {booking_ref} — meet us at Floor {car.floor.number}, Bay {car.bay_code}.',
    )
    return redirect('showroom:bookings')


def compare_view(request):
    slugs = [s.strip() for s in request.GET.get('cars', '').split(',') if s.strip()]
    all_cars = Car.objects.select_related('floor').all()
    if slugs:
        selected = list(Car.objects.filter(slug__in=slugs[:3]).select_related('floor'))
    else:
        # Sensible default trio spanning all 3 floors
        selected = []
        for fnum in (1, 2, 3):
            c = Car.objects.filter(floor__number=fnum).select_related('floor').first()
            if c:
                selected.append(c)

    compare_rows = [
        (c, c.estimate_on_road_ka('KA-01')) for c in selected
    ]
    return render(request, 'showroom/compare.html', {
        'all_cars': all_cars,
        'selected_cars': selected,
        'compare_items': compare_rows,
        'selected_slugs': [c.slug for c in selected],
    })


def location_view(request):
    floors = Floor.objects.prefetch_related('cars').all()
    return render(request, 'showroom/location.html', {
        'floors': floors,
    })


@login_required(login_url='login')
def wishlist_view(request):
    items = WishlistItem.objects.filter(user=request.user).select_related('car', 'car__floor')
    return render(request, 'showroom/wishlist.html', {
        'items': items,
    })


@login_required(login_url='login')
def bookings_view(request):
    bookings = TestDriveBooking.objects.filter(user=request.user).select_related('car', 'car__floor')
    return render(request, 'showroom/bookings.html', {
        'bookings': bookings,
    })


@login_required(login_url='login')
def cancel_booking_view(request, booking_id):
    booking = get_object_or_404(TestDriveBooking, id=booking_id, user=request.user)
    if request.method == 'POST' and booking.status != 'Cancelled':
        booking.status = 'Cancelled'
        booking.save(update_fields=['status'])
        messages.info(request, f'Booking {booking.booking_ref} has been cancelled.')
    return redirect(reverse('showroom:bookings'))
