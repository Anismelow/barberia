from rest_framework import viewsets

from apps.cuentas.permissions import EsPersonalOSoloLectura

from .models import Servicio
from .serializers import ServicioSerializer


class ServicioViewSet(viewsets.ModelViewSet):
    serializer_class = ServicioSerializer
    permission_classes = [EsPersonalOSoloLectura]
    http_method_names = ["get", "post", "put", "patch", "head", "options"]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Servicio.objects.all()
        return Servicio.objects.filter(activo=True)
