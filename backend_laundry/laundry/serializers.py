from rest_framework import serializers
from .models import Karyawan, Customer, Booking

class KaryawanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Karyawan
        fields = '__all__'


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    customer = CustomerSerializer(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.all(),
        source='customer',
        write_only=True
    )

    karyawan = KaryawanSerializer(read_only=True)
    karyawan_id = serializers.PrimaryKeyRelatedField(
        queryset=Karyawan.objects.all(),
        source='karyawan',
        write_only=True
    )

    class Meta:
        model = Booking
        fields = [
            "id",
            "kode",
            "layanan",
            "status",
            "harga",
            "customer",        # read-only
            "customer_id",     # write-only
            "karyawan",        # read-only
            "karyawan_id",     # write-only
        ]


