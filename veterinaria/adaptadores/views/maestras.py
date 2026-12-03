from dataclasses import asdict
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from veterinaria.adaptadores.permisos import PermisoClinica
from veterinaria.adaptadores.serializers.entradas import DuenoEntrada, MascotaEntrada, ServicioEntrada
from veterinaria.application.use_cases import dueno_use_cases as d
from veterinaria.application.use_cases import mascota_use_cases as m
from veterinaria.application.use_cases import servicio_use_cases as s
from veterinaria.infrastructure import di

class maestraViewSet(viewsets.ViewSet):
    permission_classes = [PermisoClinica]
    lookup_value_regex = "[^/]+"

    def list(self, request):
        filas = self.listado(self.repo()).ejecutar()
        return Response([asdict(fila) for fila in filas])

    def retrieve(self, request, pk=None):
        return Response(asdict(self.consulta(self.repo()).ejecutar(pk)))

    def escritura(self):
        return [self.repo()]

    def create(self, request):
        entrada = self.entrada(data=request.data)
        entrada.is_valid(raise_exception=True)
        fila = self.alta(*self.escritura()).ejecutar(entrada.validated_data)
        return Response(asdict(fila), status=201)

    def partial_update(self, request, pk=None):
        entrada = self.entrada(data=request.data, partial=True)
        entrada.is_valid(raise_exception=True)
        datos = entrada.validated_data
        if "rut" in datos and datos["rut"] != pk:
            raise ValidationError("El RUT identifica al dueño y es inmutable.")
        fila = self.edicion(*self.escritura()).ejecutar(pk, datos)
        return Response(asdict(fila))

    def destroy(self, request, pk=None):
        self.baja(self.repo()).ejecutar(pk)
        return Response(status=204)

class DuenoViewSet(maestraViewSet):
    entrada = DuenoEntrada
    repo = staticmethod(di.get_dueno_repository)
    listado, consulta = d.ListarDuenosUseCase, d.ObtenerDuenoUseCase
    alta, edicion, baja = d.CrearDuenoUseCase, d.ActualizarDuenoUseCase, d.EliminarDuenoUseCase

class MascotaViewSet(maestraViewSet):
    lookup_value_regex = "[0-9]+"
    entrada = MascotaEntrada
    repo = staticmethod(di.get_mascota_repository)
    listado, consulta = m.ListarMascotasUseCase, m.ObtenerMascotaUseCase
    alta, edicion, baja = m.CrearMascotaUseCase, m.ActualizarMascotaUseCase, m.EliminarMascotaUseCase
    def escritura(self):
        return [self.repo(), di.get_dueno_repository()]

class ServicioViewSet(maestraViewSet):
    lookup_value_regex = "[0-9]+"
    entrada = ServicioEntrada
    repo = staticmethod(di.get_servicio_repository)
    listado, consulta = s.ListarServiciosUseCase, s.ObtenerServicioUseCase
    alta, edicion, baja = s.CrearServicioUseCase, s.ActualizarServicioUseCase, s.EliminarServicioUseCase
