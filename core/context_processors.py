from .models import Bookings, EventPackage, Category
from datetime import date

def dashboard_stats(request):
    return {
        'total_bookings': Bookings.objects.count(),
        'total_packages': EventPackage.objects.count(),
        'total_categories': Category.objects.count(),
        'upcoming_events': Bookings.objects.filter(event_date__gte=date.today()).count(),
    }
