import random
import string
from django.db import models
from django.contrib.auth.models import User


def generate_booking_ref():
    # booking ref like MMT-78492
    digits = ''.join(random.choices(string.digits, k=5))
    return f'MMT-{digits}'


class Booking(models.Model):
    SERVICE_CHOICES = [
        ('flight', 'Flight'),
        ('hotel', 'Hotel'),
        ('holiday', 'Holiday Package'),
        ('train', 'Train'),
    ]

    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    service_type = models.CharField(max_length=20, choices=SERVICE_CHOICES, default='hotel')
    title = models.CharField(max_length=200)
    booking_reference = models.CharField(max_length=20, unique=True, default=generate_booking_ref)
    travel_date = models.DateField()
    passenger_name = models.CharField(max_length=100)
    passenger_email = models.EmailField(blank=True)
    passenger_phone = models.CharField(max_length=20)
    special_request = models.TextField(blank=True)
    total_price = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.booking_reference} - {self.title} ({self.status})"
