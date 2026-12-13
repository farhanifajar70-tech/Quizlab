from django.urls import path

from . import views

urlpatterns = [
    path("", views.daftar_latihan, name="daftar_latihan"),
    path("latihan/<int:paket_id>/", views.kerjakan, name="kerjakan"),
]