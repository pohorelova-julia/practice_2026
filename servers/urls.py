from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api.views import ClientServerViewSet

router = DefaultRouter()
router.register(r"api/servers", ClientServerViewSet)

urlpatterns = [
    # Home сторінка з входом адміністратора
    path("", views.home, name="home"),

    # Панель адміністратора (Dashboard)
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),

    # CRUD маршрути для серверів
    path("list/", views.server_list, name="server_list"),
    path("create/", views.server_create, name="server_create"),
    path("<int:pk>/update/", views.server_update, name="server_update"),
    path("<int:pk>/delete/", views.server_delete, name="server_delete"),

    # API маршрути
    path("", include(router.urls)),
]
