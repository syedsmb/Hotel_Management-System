from django.shortcuts import render, redirect
from rest_framework import viewsets, generics
from .models import Room, Booking
from .serializers import RoomSerializer, BookingSerializer
from rest_framework.parsers import MultiPartParser, FormParser
from django.utils import timezone
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse


def index(request):
    return render(request, 'hotel/index.html')

def welcome(request):
    return render(request, 'hotel/welcome.html')

def rooms(request):
    return render(request, 'hotel/rooms.html')

def booking_confirmation(request):
    context = {
        'room': request.GET.get('room'),
        'guest': request.GET.get('guest'),
        'check_in': request.GET.get('check_in'),
        'check_out': request.GET.get('check_out'),
        'price': request.GET.get('price'),
    }
    return render(request, 'hotel/booking_confirmation.html', context)


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


class RoomListAPI(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer


class BookingCreateAPI(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    parser_classes = [MultiPartParser, FormParser]

def booking_summary(request):
    bookings = Booking.objects.all()
    total_bookings = bookings.count()

    context = {
        'bookings': bookings,
        'total_bookings': total_bookings,
        'today': timezone.now().date()
    }
    return render(request, 'hotel/booking_summary.html', context)

def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.delete()
    return redirect('booking_summary')


def api_root(request):
    return JsonResponse({
        "rooms_endpoint": "/api/rooms/",
        "bookings_endpoint": "/api/bookings/",
        "message": "Welcome to the Hotel API 🎉"
    })

@api_view(['GET'])
def api_root(request, format=None):
    return Response({
        'rooms': reverse('api_rooms', request=request, format=format),
        'bookings': reverse('api_bookings', request=request, format=format)
    })

def api_home(request):
    return render(request, 'hotel/api_root.html')