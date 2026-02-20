from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('categories/', views.categories, name='categories'),
    path('packages/', views.packages, name='packages'),
    path('categories/<int:category_id>/', views.packages_by_category, name='packages_by_category'),
    path('bookings/', views.bookings, name='bookings'),
    path('book/<int:package_id>/', views.book_package, name='book_package'),  # NEW
    path('booking/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('booking/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'), 
    path('booking/<int:booking_id>/', views.booking_detail, name='booking_detail'),  # NEW
    path('booking/<int:booking_id>/payment/', views.dummy_payment, name='dummy_payment'),
]


