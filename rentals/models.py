from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('USER', 'User'),
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='USER'
    )

    phone = models.CharField(max_length=15)
    address = models.TextField()
    license_number = models.CharField(max_length=50)



    def __str__(self):
        return self.username


class Vehicle(models.Model):
    VEHICLE_TYPES = (
        ('Bike', 'Bike'),
        ('Car', 'Car'),
    )

    FUEL_TYPES = (
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('Electric', 'Electric'),
    )

    TRANSMISSION_TYPES = (
        ('Manual', 'Manual'),
        ('Automatic', 'Automatic'),
    )

    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_TYPES)
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPES)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_TYPES)
    seat_capacity = models.PositiveIntegerField()
    mileage = models.CharField(max_length=50)
    registration_number = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    vehicle_image = models.ImageField(upload_to='vehicles/', null=True, blank=True)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.model}"

class Booking(models.Model):

    BOOKING_STATUS = (
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
    )

    PAYMENT_STATUS = (
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
        ('Failed', 'Failed'),
        ('Refunded', 'Refunded'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE
    )

    start_date = models.DateField()

    end_date = models.DateField()

    booking_date = models.DateTimeField(
        auto_now_add=True
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    booking_status = models.CharField(
        max_length=20,
        choices=BOOKING_STATUS,
        default='Pending'
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='Pending'
    )

    payment_id = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.vehicle.name}"

class Review(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE
    )

    rating = models.PositiveSmallIntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.vehicle.name} ({self.rating})"

class Review(models.Model):

    RATING_CHOICES = (
        (1, "1 Star"),
        (2, "2 Stars"),
        (3, "3 Stars"),
        (4, "4 Stars"),
        (5, "5 Stars"),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    rating = models.IntegerField(choices=RATING_CHOICES)

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.vehicle.name} ({self.rating})"


class Payment(models.Model):

    PAYMENT_STATUS = (

        ('Pending','Pending'),

        ('Success','Success'),

        ('Failed','Failed'),

        ('Refunded','Refunded')

    )


    booking=models.ForeignKey(

        Booking,

        on_delete=models.CASCADE

    )


    amount=models.DecimalField(

        max_digits=10,

        decimal_places=2

    )


    razorpay_order_id=models.CharField(

        max_length=200

    )


    razorpay_payment_id=models.CharField(

        max_length=200,

        null=True,

        blank=True

    )


    razorpay_signature=models.CharField(

        max_length=300,

        null=True,

        blank=True

    )


    payment_status=models.CharField(

        max_length=20,

        choices=PAYMENT_STATUS,

        default='Pending'

    )


    created_at=models.DateTimeField(

        auto_now_add=True

    )


    def __str__(self):

        return self.razorpay_order_id