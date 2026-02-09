from rest_framework import serializers
from .models import ClientServer

class ClientServerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientServer
        fields = "__all__"
