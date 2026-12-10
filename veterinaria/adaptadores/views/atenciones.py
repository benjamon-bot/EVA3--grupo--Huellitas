from ..listados import pagina, contexto
from ..serializers.salidas import AtencionSalida
from rest_framework.exceptions import NotFound
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from veterinaria.adaptadores.permisos import PermisoClinica
from veterinaria.adaptadores.serializers.entradas import AtencionEntrada, EstadoEntrada, LineaEntrada
from veterinaria.application.use_cases import atencion_use_cases as casos
from veterinaria.application.use_cases.detalle_use_cases import ReemplazarDetalles
from veterinaria.infrastructure import di

def salida(atencion):
    return AtencionSalida(atencion, context=contexto(AtencionSalida)).data

class AtencionViewSet(viewsets.ViewSet):
    permission_classes = [PermisoClinica]
    lookup_value_regex = "[0-9]+"

    def list(self, request):
        caso = casos.ListarAtencionesUseCase(di.get_atencion_repository())
        return pagina(request, caso.ejecutar(), AtencionSalida,
                      ("motivo", "diagnostico"), "estado")

    def retrieve(self, request, pk=None):
        caso = casos.ObtenerAtencionUseCase(di.get_atencion_repository())
        return Response(salida(caso.ejecutar(pk)))

    def create(self, request):
        entrada = AtencionEntrada(data=request.data)
        entrada.is_valid(raise_exception=True)
        caso = casos.CrearAtencionUseCase(di.get_atencion_repository(),
                    di.get_mascota_repository(), di.get_servicio_repository())
        return Response(salida(caso.ejecutar(entrada.validated_data)), status=201)

    @action(detail=True, methods=["patch"])
    def estado(self, request, pk=None):
        entrada = EstadoEntrada(data=request.data)
        entrada.is_valid(raise_exception=True)
        caso = casos.CambiarEstadoAtencionUseCase(di.get_atencion_repository())
        return Response(salida(caso.ejecutar(pk, entrada.validated_data["estado"])))

    @action(detail=True, methods=["get", "put"])
    def detalles(self, request, pk=None):
        repo = di.get_atencion_repository()
        if request.method == "GET":
            caso = casos.ObtenerAtencionUseCase(repo)
            return Response(salida(caso.ejecutar(pk))["detalles"])
        entrada = LineaEntrada(data=request.data, many=True, allow_empty=False)
        entrada.is_valid(raise_exception=True)
        caso = ReemplazarDetalles(repo, di.get_servicio_repository())
        return Response(salida(caso.ejecutar(pk, entrada.validated_data)))

    @action(detail=True, methods=["get"], url_path=r"detalles/(?P<servicio_id>[0-9]+)")
    def linea(self, request, pk=None, servicio_id=None):
        caso = casos.ObtenerAtencionUseCase(di.get_atencion_repository())
        for detalle in salida(caso.ejecutar(pk))["detalles"]:
            if detalle["servicio_id"] == int(servicio_id):
                return Response(detalle)
        raise NotFound("Línea inexistente.")

    def destroy(self, request, pk=None):
        casos.EliminarAtencionUseCase(di.get_atencion_repository()).ejecutar(pk)
        return Response(status=204)
