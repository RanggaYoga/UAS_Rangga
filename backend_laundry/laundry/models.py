from django.db import models

class Karyawan(models.Model):
    nama = models.CharField(max_length=200)
    umur = models.IntegerField()
    alamat = models.TextField()
    telepon = models.CharField(max_length=20)

    def __str__(self):
        return self.nama


class Customer(models.Model):
    nama = models.CharField(max_length=200)
    alamat = models.TextField()
    telepon = models.CharField(max_length=20)

    def __str__(self):
        return self.nama


class Booking(models.Model):
    kode = models.CharField(max_length=50)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="booking")
    layanan = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    harga = models.DecimalField(max_digits=12, decimal_places=2)
    karyawan = models.ForeignKey(Karyawan, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.kode