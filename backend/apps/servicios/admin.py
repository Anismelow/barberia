from django.contrib import admin

from .models import Servicio


@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "duracion_minutos", "precio", "activo", "orden")
    list_editable = ("precio", "activo", "orden")
    list_filter = ("activo",)
    search_fields = ("nombre",)
