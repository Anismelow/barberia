from django.db import models


class Servicio(models.Model):
    nombre = models.CharField("nombre", max_length=100, unique=True)
    descripcion = models.TextField("descripción", blank=True)
    duracion_minutos = models.PositiveSmallIntegerField("duración (minutos)")
    precio = models.DecimalField("precio (€)", max_digits=6, decimal_places=2)
    activo = models.BooleanField("activo", default=True)
    orden = models.PositiveSmallIntegerField("orden", default=0)

    class Meta:
        verbose_name = "servicio"
        verbose_name_plural = "servicios"
        ordering = ("orden", "nombre")
        constraints = [
            models.CheckConstraint(
                condition=models.Q(duracion_minutos__gt=0),
                name="servicio_duracion_mayor_que_cero",
                violation_error_message="La duración tiene que ser mayor que 0.",
            ),
            models.CheckConstraint(
                condition=models.Q(precio__gte=0),
                name="servicio_precio_no_negativo",
                violation_error_message="El precio no puede ser negativo.",
            ),
        ]

    def __str__(self):
        return self.nombre
