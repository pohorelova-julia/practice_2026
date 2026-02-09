from django.contrib import admin
from .models import ClientServer

@admin.register(ClientServer)
class ClientServerAdmin(admin.ModelAdmin):
    list_display = ("name", "ip_address", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("name", "ip_address")
