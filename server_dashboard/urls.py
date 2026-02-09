from django.contrib import admin
from django.urls import path, include
from servers.views import home
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Адмінка Django
    path("admin/", admin.site.urls),

    # Маршрути для додатку servers
    path("servers/", include("servers.urls")),

    # Головна сторінка
    path("", home, name="home"),

    # JWT токени для API
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Авторизація (login/logout)
    path("accounts/", include("django.contrib.auth.urls")),
]
