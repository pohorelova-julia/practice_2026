from rest_framework import viewsets
from ..models import ClientServer
from ..serializers import ClientServerSerializer
from ..permissions import IsAdminOrReadOnly

class ClientServerViewSet(viewsets.ModelViewSet):
    queryset = ClientServer.objects.all()
    serializer_class = ClientServerSerializer
    permission_classes = [IsAdminOrReadOnly]
