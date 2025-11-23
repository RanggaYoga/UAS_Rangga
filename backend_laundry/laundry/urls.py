from rest_framework.routers import DefaultRouter
from .views import KaryawanViewSet, CustomerViewSet, BookingViewSet, track_booking
from django.urls import path

router = DefaultRouter()
router.register('karyawan', KaryawanViewSet)
router.register('customer', CustomerViewSet)
router.register('booking', BookingViewSet)

urlpatterns = router.urls + [
    path("booking/by-kode/<str:kode>/", track_booking),
]