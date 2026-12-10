from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView
from veterinaria.application.use_cases.reporte_use_cases import (
    IngresosPorServicio,
)
from veterinaria.infrastructure import di
from ..permisos import PermisoClinica


class Rango(serializers.Serializer):
    desde = serializers.DateField()
    hasta = serializers.DateField()

    def validate(self, datos):
        if datos["desde"] > datos["hasta"]:
            raise serializers.ValidationError({
                "hasta": "Debe ser igual o posterior a desde."
            })
        return datos


class ReporteIngresos(APIView):
    permission_classes = [PermisoClinica]

    def get(self, request):
        rango = Rango(data=request.query_params)
        rango.is_valid(raise_exception=True)
        caso = IngresosPorServicio(
            di.get_atencion_repository(), di.get_servicio_repository()
        )
        return Response(caso.ejecutar(**rango.validated_data))
