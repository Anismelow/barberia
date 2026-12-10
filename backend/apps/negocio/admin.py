from django.contrib import admin

from .models import CierreLocal, ConfiguracionNegocio


@admin.register(ConfiguracionNegocio)
class ConfiguracionNegocioAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not ConfiguracionNegocio.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(CierreLocal)
class CierreLocalAdmin(admin.ModelAdmin):
    list_display = ("motivo", "fecha_inicio", "fecha_fin")
    date_hierarchy = "fecha_inicio"
