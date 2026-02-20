from django.shortcuts import render, get_object_or_404, redirect
from django.core.exceptions import ValidationError
from datetime import date, datetime
from .models import Category, EventPackage, Bookings
from django.views.decorators.http import require_POST
from django.views.decorators.http import require_POST

@require_POST
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Bookings, id=booking_id)
    booking.delete()
    return redirect("bookings")
@require_POST
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Bookings, id=booking_id)
    booking.delete()
    return redirect("bookings")
# Home dashboard
def home(request):
    context = {
        'total_bookings': Bookings.objects.count(),
        'total_packages': EventPackage.objects.count(),
        'total_categories': Category.objects.count(),
        'upcoming_events': Bookings.objects.filter(event_date__gte=date.today()).count()
    }
    return render(request, 'home.html', context)

# Categories list
def categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

# All packages
def packages(request):
    packages = EventPackage.objects.all()
    return render(request, 'packages.html', {'packages': packages})

# Packages by category
def packages_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    packages = EventPackage.objects.filter(category=category)
    return render(request, 'packages.html', {'packages': packages, 'category': category})

# Book a package
def book_package(request, package_id):
    package = get_object_or_404(EventPackage, id=package_id)
    if request.method == "POST":
        # Convert event_date string to a proper date object
        event_date_str = request.POST.get("event_date")
        event_date = None
        if event_date_str:
            try:
                event_date = datetime.strptime(event_date_str, "%Y-%m-%d").date()
            except ValueError:
                event_date = None

        booking = Bookings(
            customer_name=request.POST.get("customer_name", "Unknown"),
            email=request.POST.get("email", ""),
            phone=request.POST.get("phone", ""),
            event_package=package,
            event_date=event_date,
            guest_count=request.POST.get("guest_count", 1),
            description=request.POST.get("description", ""),
            contact_info=request.POST.get("contact_info", "")
        )
        try:
            booking.clean()  # run validations (no past dates, no double bookings)
            booking.save()
            return render(request, "booking_success.html", {"booking": booking})
        except ValidationError as e:
            return render(request, "booking.html", {
                "package": package,
                "today": date.today(),
                "errors": e.message_dict
            })
    return render(request, "booking.html", {"package": package, "today": date.today()})

# Bookings list
def bookings(request):
    bookings = Bookings.objects.all()
    context = {
        'bookings': bookings,
        'total_bookings': Bookings.objects.count(),
        'total_packages': EventPackage.objects.count(),
        'total_categories': Category.objects.count(),
        'upcoming_events': Bookings.objects.filter(event_date__gte=date.today()).count()
    }
    return render(request, 'bookings.html', context)

# Booking detail
def booking_detail(request, booking_id):
    booking = get_object_or_404(Bookings, id=booking_id)
    return render(request, "booking_detail.html", {"booking": booking})
from django.shortcuts import render, get_object_or_404
from .models import Bookings

def dummy_payment(request, booking_id):
    booking = get_object_or_404(Bookings, id=booking_id)
    if request.method == "POST":
        # Simulate payment success
        booking.payment_status = "Paid"
        booking.save()
        # ✅ Render success template directly (no redirect)
        return render(request, "payment_success.html", {"booking": booking})
    # Show dummy payment page if GET request
    return render(request, "dummy_payment.html", {"booking": booking})

def categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})
