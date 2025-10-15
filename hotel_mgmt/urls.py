"""
URL configuration for hotel_mgmt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from hotel import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hotel.urls')),
    path('', views.welcome, name='welcome'),
    path('api/', views.api_home, name='api_home'),
    path('rooms/', views.rooms, name='rooms'),
    path('booking-confirmation/', views.booking_confirmation, name='booking_confirmation'),

    # 👇 Add this line before api/rooms and api/bookings
    path('api/', views.api_root, name='api_root'),

    path('api/rooms/', views.RoomListAPI.as_view(), name='api_rooms'),
    path('api/bookings/', views.BookingCreateAPI.as_view(), name='api_bookings'),

    path('booking-summary/', views.booking_summary, name='booking_summary'),
    path('booking-summary/cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)