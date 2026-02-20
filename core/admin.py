from django.contrib import admin
from .models import Category, EventPackage, Bookings

admin.site.register(Category)
admin.site.register(EventPackage)
admin.site.register(Bookings)
