from django.db import models

from accounts.models import User
from campuses.models import Campus
from inventory.models import CampusStock
from services.models import Service


class Booking(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    # We need to know which campus's projector stock is being booked.
    campus = models.ForeignKey(
        Campus,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    start_date = models.DateField()

    end_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    total_cost = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Booking #{self.id}"


class BookingItem(models.Model):

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='items'
    )

    stock = models.ForeignKey(
        CampusStock,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField()

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.quantity} × {self.stock.item.name}"


class BookingService(models.Model):

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='services'
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.PROTECT
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.service.name