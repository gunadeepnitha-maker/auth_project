import json
from django.db import models
from django.contrib.auth.models import User


class Floor(models.Model):
    THEME_CHOICES = [
        ('light', 'Daylight Gallery'),
        ('warm', 'Warm Timber Lounge'),
        ('dark', 'Twilight Sky Deck'),
    ]

    number = models.PositiveSmallIntegerField(unique=True)
    name = models.CharField(max_length=100)
    short_title = models.CharField(max_length=40)
    wing_label = models.CharField(max_length=120)
    tagline = models.CharField(max_length=180)
    description = models.TextField()
    theme = models.CharField(max_length=12, choices=THEME_CHOICES, default='light')
    area_sqft = models.PositiveIntegerField(default=14000)
    bay_prefix = models.CharField(max_length=4, default='A')
    image_static = models.CharField(max_length=200, blank=True)
    highlights_json = models.TextField(default='[]')

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"Floor {self.number} — {self.name}"

    @property
    def highlights(self):
        try:
            return json.loads(self.highlights_json)
        except (ValueError, TypeError):
            return []


class Car(models.Model):
    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('Strong Hybrid', 'Strong Hybrid'),
        ('Electric', 'Electric'),
        ('CNG', 'CNG'),
    ]

    BODY_CHOICES = [
        ('Hatchback', 'Hatchback'),
        ('Compact Sedan', 'Compact Sedan'),
        ('Performance Sedan', 'Performance Sedan'),
        ('Compact SUV', 'Compact SUV'),
        ('Mid-Size SUV', 'Mid-Size SUV'),
        ('Flagship SUV', 'Flagship SUV'),
        ('7-Seat SUV', '7-Seat SUV'),
        ('4x4 SUV', '4x4 SUV'),
        ('7-Seat MPV', '7-Seat MPV'),
    ]

    floor = models.ForeignKey(Floor, on_delete=models.CASCADE, related_name='cars')
    bay_code = models.CharField(max_length=12)
    brand = models.CharField(max_length=60)
    name = models.CharField(max_length=80)
    slug = models.SlugField(max_length=120, unique=True)
    variant = models.CharField(max_length=100)
    body_type = models.CharField(max_length=30, choices=BODY_CHOICES)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    transmission = models.CharField(max_length=60)
    ex_showroom_price = models.PositiveIntegerField(help_text='Ex-showroom Bengaluru price in INR')
    engine_or_battery = models.CharField(max_length=80)
    power_output = models.CharField(max_length=40)
    torque_output = models.CharField(max_length=40, blank=True)
    mileage_or_range = models.CharField(max_length=60)
    seating_capacity = models.PositiveSmallIntegerField(default=5)
    boot_space_litres = models.PositiveIntegerField(default=350)
    airbags = models.PositiveSmallIntegerField(default=6)
    safety_rating = models.CharField(max_length=60)
    emission_standard = models.CharField(max_length=60, default='BS-VI Phase 2 (RDE)')
    legal_cert = models.CharField(
        max_length=140,
        default='CMVR / ARAI Approved · HSRP & FASTag Ready',
    )
    color_options_json = models.TextField(default='[]')
    key_features_json = models.TextField(default='[]')
    image_static = models.CharField(max_length=200, blank=True)
    accent_color = models.CharField(max_length=12, default='#B86A2E')
    is_featured = models.BooleanField(default=False)
    is_in_stock = models.BooleanField(default=True)
    summary = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['floor__number', 'bay_code']

    def __str__(self):
        return f"{self.brand} {self.name} ({self.variant})"

    @property
    def full_name(self):
        return f"{self.brand} {self.name}"

    @property
    def price_lakhs(self):
        return f"{self.ex_showroom_price / 100000:.2f}"

    @property
    def colors(self):
        try:
            return json.loads(self.color_options_json)
        except (ValueError, TypeError):
            return []

    @property
    def key_features(self):
        try:
            return json.loads(self.key_features_json)
        except (ValueError, TypeError):
            return []

    @property
    def is_ev(self):
        return self.fuel_type == 'Electric'

    def estimate_on_road_ka(self, rto_code='KA-01'):
        """Indicative Bengaluru on-road price breakdown in INR."""
        base = self.ex_showroom_price
        if self.is_ev:
            road_tax = int(base * 0.04) if base > 2500000 else 0
            ev_note = 'Karnataka EV Policy exemption applied' if road_tax == 0 else 'KA EV slab (above ₹25L) estimate'
        else:
            if base < 1000000:
                rate = 0.145
            elif base < 2000000:
                rate = 0.175
            else:
                rate = 0.195
            road_tax = int(base * rate)
            ev_note = f'KA Life-Time Tax + Infra Cess ({rto_code})'

        insurance = int(base * 0.036)
        hsrp_fastag_reg = 2850
        tcs = int(base * 0.01) if base > 1000000 else 0
        total = base + road_tax + insurance + hsrp_fastag_reg + tcs
        return {
            'rto_code': rto_code,
            'ex_showroom': base,
            'road_tax': road_tax,
            'insurance': insurance,
            'hsrp_fastag_reg': hsrp_fastag_reg,
            'tcs': tcs,
            'total': total,
            'total_lakhs': f"{total / 100000:.2f}",
            'note': ev_note,
        }


class WishlistItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='guna_wishlist')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='wishlisted_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'car')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} ♥ {self.car.full_name}"


class TestDriveBooking(models.Model):
    STATUS_CHOICES = [
        ('Confirmed', 'Confirmed'),
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    SLOT_CHOICES = [
        ('10:30 AM', '10:30 AM — Morning Drive'),
        ('12:00 PM', '12:00 PM — Midday Slot'),
        ('02:30 PM', '02:30 PM — Afternoon Slot'),
        ('04:30 PM', '04:30 PM — Golden Hour'),
        ('06:15 PM', '06:15 PM — MG Road Evening'),
    ]

    RTO_CHOICES = [
        ('KA-01', 'KA-01 · Bengaluru Central (Koramangala)'),
        ('KA-03', 'KA-03 · Bengaluru East (Indiranagar)'),
        ('KA-04', 'KA-04 · Bengaluru North (Yeshwanthpur)'),
        ('KA-05', 'KA-05 · Bengaluru South (Jayanagar)'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='test_drive_bookings')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='test_drives')
    preferred_date = models.DateField()
    preferred_slot = models.CharField(max_length=20, choices=SLOT_CHOICES)
    phone = models.CharField(max_length=20)
    rto_code = models.CharField(max_length=10, choices=RTO_CHOICES, default='KA-01')
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmed')
    booking_ref = models.CharField(max_length=24, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.booking_ref} · {self.user.username} · {self.car.full_name}"
