# from django.urls import path, include
# from rest_framework import routers 
# from .views import RoomViewSet, BookingViewSet, index
# from . import views

# router = routers.DefaultRouter()
# router.register(r'rooms', RoomViewSet)
# router.register(r'bookings', BookingViewSet)

# urlpatterns = [
#     path('', index, name='index'),
#     path('api/', include(router.urls)),
#     path('', views.welcome, name='welcome'),
#     path('rooms/', views.rooms, name='rooms'),
#     path('booking-confirmation/', views.booking_confirmation, name='booking_confirmation'),
#     path('api/rooms/', views.RoomListAPI.as_view(), name='api_rooms'),
#     path('api/bookings/', views.BookingCreateAPI.as_view(), name='api_bookings'),

# ]

from django.urls import path, include
from rest_framework import routers
from .views import RoomViewSet, BookingViewSet
from . import views

router = routers.DefaultRouter()
router.register(r'rooms', RoomViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('rooms/', views.rooms, name='rooms'),
    path('booking-confirmation/', views.booking_confirmation, name='booking_confirmation'),

    path('api/', include(router.urls)),
    path('api/rooms/', views.RoomListAPI.as_view(), name='api_rooms'),
    path('api/bookings/', views.BookingCreateAPI.as_view(), name='api_bookings'),
    path('booking-summary/', views.booking_summary, name='booking_summary'),
    path('booking-summary/cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

]
