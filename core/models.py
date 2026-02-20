from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError

# ---------------- Package Model ----------------
class Package(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


# ---------------- Category Model ----------------
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Category Name")
    description = models.TextField(blank=True, verbose_name="Description")

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name


# ---------------- EventPackage Model ----------------
class EventPackage(models.Model):
    name = models.CharField(max_length=150, verbose_name="Package Name")
    description = models.TextField(blank=True, verbose_name="Package Description")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price (₹)")
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='packages'
    )
    image = models.ImageField(
        upload_to='package_images/',
        blank=True,
        null=True,
        verbose_name="Package Image"
    )

    class Meta:
        verbose_name = "Event Package"
        verbose_name_plural = "Event Packages"
        ordering = ['category', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"


# ---------------- Bookings Model ----------------
class Bookings(models.Model):

    payment_status = models.CharField(
        max_length=20,
        choices=[("Pending", "Pending"), ("Paid", "Paid"), ("Cancelled", "Cancelled")],
        default="Pending",
        verbose_name="Payment Status"
    )
    customer_name = models.CharField(
        max_length=200,
        verbose_name="Customer Name",
        default="Unknown"
    )

    email = models.EmailField(
        verbose_name="Email Address",
        default="example@email.com"
    )

    phone = models.CharField(
        max_length=15,
        verbose_name="Phone Number",
        default="0000000000"
    )

    event_package = models.ForeignKey(
        EventPackage,
        on_delete=models.CASCADE,
        related_name='bookings',
        verbose_name="Event Package"
    )

    event_date = models.DateField(
        verbose_name="Event Date"
    )

    guest_count = models.PositiveIntegerField(
        verbose_name="Number of Guests",
        default=1
    )

    description = models.TextField(
        blank=True,
        verbose_name="Event Description"
    )

    contact_info = models.CharField(
        max_length=150,
        verbose_name="Additional Contact Info",
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At"
    )

    class Meta:
        verbose_name = "Booking"
        verbose_name_plural = "Bookings"
        ordering = ['-created_at']
        # 🚫 Prevent duplicate bookings for the same package on the same date
        unique_together = ('event_package', 'event_date')

    def clean(self):
        # 🚫 Rule 1: Prevent booking in past dates
        if self.event_date < timezone.now().date():
            raise ValidationError({
                'event_date': "You cannot book an event in the past."
            })

        # 🚫 Rule 2: Prevent double booking
        if Bookings.objects.filter(
            event_package=self.event_package,
            event_date=self.event_date
        ).exclude(id=self.id).exists():
            raise ValidationError({
                'event_date': "This package is already booked for that date."
            })

    def __str__(self):
        return f"{self.customer_name} - {self.event_package.name}"