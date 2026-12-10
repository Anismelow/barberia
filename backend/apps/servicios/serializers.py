from rest_framework import serializers

from .models import Servicio


class ServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicio
        fields = [
            "id",
            "nombre",
            "descripcion",
            "duracion_minutos",
            "precio",
            "activo",
            "orden",
        ]

    def validate_duracion_minutos(self, valor):
        if valor <= 0:
            raise serializers.ValidationError("La duración tiene que ser mayor que 0.")
        return valor

    def validate_precio(self, valor):
        if valor < 0:
            raise serializers.ValidationError("El precio no puede ser negativo.")
        return valor
