from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="latihan/login.html"),
        name="login_siswa",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout_siswa"),
    path("", include("latihan.urls")),
]