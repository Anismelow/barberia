from django.db import models


class ConfiguracionNegocio(models.Model):
    """Datos y reglas del negocio. Solo existe un registro (id=1)."""

    nombre = models.CharField("nombre", max_length=100)
    direccion = models.CharField("dirección", max_length=200, blank=True)
    telefono = models.CharField("teléfono", max_length=20, blank=True)

    antelacion_minima_minutos = models.PositiveSmallIntegerField(
        "antelación mínima para reservar (minutos)", default=60
    )
    antelacion_maxima_dias = models.PositiveSmallIntegerField(
        "antelación máxima para reservar (días)", default=30
    )
    horas_limite_cancelacion = models.PositiveSmallIntegerField(
        "horas límite para cancelar", default=4
    )
    margen_entre_citas_minutos = models.PositiveSmallIntegerField(
        "margen entre citas (minutos)", default=5
    )
    max_reservas_pendientes = models.PositiveSmallIntegerField(
        "máximo de reservas pendientes por cliente", default=2
    )
    ausencias_para_bloquear = models.PositiveSmallIntegerField(
        "ausencias para bloquear la reserva online", default=2
    )

    class Meta:
        verbose_name = "configuración del negocio"
        verbose_name_plural = "configuración del negocio"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(id=1),
                name="configuracion_negocio_unica",
                violation_error_message="Solo puede existir una configuración.",
            ),
        ]

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def obtener(cls):
        configuracion, _ = cls.objects.get_or_create(
            pk=1, defaults={"nombre": "Mi barbería"}
        )
        return configuracion


class CierreLocal(models.Model):
    """Días en los que el local está cerrado (festivos, vacaciones...)."""

    fecha_inicio = models.DateField("desde")
    fecha_fin = models.DateField("hasta")
    motivo = models.CharField("motivo", max_length=100)

    class Meta:
        verbose_name = "cierre del local"
        verbose_name_plural = "cierres del local"
        ordering = ("fecha_inicio",)
        constraints = [
            models.CheckConstraint(
                condition=models.Q(fecha_fin__gte=models.F("fecha_inicio")),
                name="cierre_fin_no_anterior_al_inicio",
                violation_error_message="La fecha de fin no puede ser anterior a la de inicio.",
            ),
        ]

    def __str__(self):  # [4]
        return (
            f"{self.motivo} ({self.fecha_inicio:%d/%m/%Y} - {self.fecha_fin:%d/%m/%Y})"
        )

    @classmethod
    def esta_cerrado(cls, dia):
        """Indica si el local está cerrado ese día."""
        return cls.objects.filter(fecha_inicio__lte=dia, fecha_fin__gte=dia).exists()
