from django.db import models

class ClientServer(models.Model):
    name = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    status = models.CharField(max_length=20, choices=[
        ("running", "Running"),
        ("stopped", "Stopped"),
        ("error", "Error"),
    ], default="stopped")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.ip_address})"
