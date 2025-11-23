from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Karyawan, Customer, Booking
from .serializers import KaryawanSerializer, CustomerSerializer, BookingSerializer
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

class KaryawanViewSet(viewsets.ModelViewSet):
    queryset = Karyawan.objects.all()
    serializer_class = KaryawanSerializer


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [AllowAny]  

@api_view(["GET"])
def track_booking(request, kode):
    try:
        booking = Booking.objects.get(kode = kode)
    except Booking.DoesNotExist:
        return Response({"error": "Kode tidak ditemukan"}, status=404)

    serializer = BookingSerializer(booking)
    return Response(serializer.data)