from django.contrib import admin
from django.db import models

from veterinaria.infrastructure.models import (
    AtencionModel,
    DuenoModel,
    MascotaModel,
    ServicioModel,
)


class ConsultaAdmin(admin.ModelAdmin):
    """Las escrituras pasan por los casos de uso de la API."""
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(DuenoModel)
class DuenoAdmin(ConsultaAdmin):
    list_display = (
        "rut", "nombre", "telefono", "email",
        "direccion", "fecha_registro",
    )
    list_filter = ("fecha_registro",)
    list_display_links = ("rut", "nombre")
    search_fields = ("rut", "nombre", "email")
    ordering = ("nombre",)


@admin.register(MascotaModel)
class MascotaAdmin(ConsultaAdmin):
    list_display = (
        "id", "nombre", "especie", "raza",
        "dueno", "sexo", "activo",
    )
    list_filter = ("especie", "sexo", "activo")
    search_fields = (
        "nombre", "dueno__rut", "dueno__nombre",
    )
    ordering = ("nombre",)


@admin.register(ServicioModel)
class ServicioAdmin(ConsultaAdmin):
    list_display = (
        "id", "codigo", "nombre", "descripcion", "precio", "activo",
    )
    list_filter = ("activo",)
    search_fields = ("codigo", "nombre")
    ordering = ("nombre",)


@admin.register(AtencionModel)
class AtencionAdmin(admin.ModelAdmin):
    list_display = (
        "id", "mascota", "fecha", "motivo",
        "total", "estado", "lineas",
    )
    list_filter = ("estado", "fecha")
    search_fields = (
        "mascota__nombre", "motivo", "diagnostico",
    )
    readonly_fields = (
        "mascota", "fecha", "motivo", "diagnostico",
        "total", "estado", "lineas",
    )
    ordering = ("-id",)

    @admin.display(description="Servicios realizados")
    def lineas(self, obj):
        return ", ".join(
            f"{detalle.servicio.nombre} x {detalle.cantidad} "
            f"= ${detalle.subtotal}"
            for detalle in obj.detalles.select_related("servicio")
        )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

class LineaConsulta(models.Model):
    clave = models.CharField(primary_key=True, max_length=60)
    id_atencion = models.IntegerField()
    id_servicio = models.IntegerField()
    servicio = models.CharField(max_length=100)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        managed = False
        db_table = "vw_detalle_admin"
        verbose_name = "detalle de atención"
        verbose_name_plural = "detalles de atención"

@admin.register(LineaConsulta)
class DetalleAdmin(admin.ModelAdmin):
    list_display = ("id_atencion", "servicio", "cantidad", "precio_unitario", "subtotal")
    list_filter = ("servicio",)
    search_fields = ("clave", "servicio")
    ordering = ("-id_atencion",)
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False
