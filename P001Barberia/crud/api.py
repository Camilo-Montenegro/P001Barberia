from crud.models import cliente,turnos
from rest_framework import viewsets, permissions
from .serializers import ClienteSerializer,turnosSerializer

class clienteViewSet(viewsets.ModelViewSet):
    queryset = cliente.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = ClienteSerializer

class turnoViewSet(viewsets.ModelViewSet):
    queryset = turnos.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = turnosSerializer

