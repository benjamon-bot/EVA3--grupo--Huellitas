from ..listados import pagina, contexto
from ..serializers.salidas import DuenoSalida, MascotaSalida, ServicioSalida
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from veterinaria.adaptadores.permisos import PermisoClinica
from veterinaria.adaptadores.serializers.entradas import DuenoEntrada, MascotaEntrada, ServicioEntrada
from veterinaria.application.use_cases import dueno_use_cases as d
from veterinaria.application.use_cases import mascota_use_cases as m
from veterinaria.application.use_cases import servicio_use_cases as s
from veterinaria.infrastructure import di

class MaestraViewSet(viewsets.ViewSet):
    permission_classes = [PermisoClinica]
    lookup_value_regex = "[^/]+"

    def representar(self, fila):
        return self.salida(fila, context=contexto(self.salida)).data

    def list(self, request):
        filas = self.listado(self.repo()).ejecutar()
        return pagina(request, filas, self.salida, self.campos, self.filtro)

    def retrieve(self, request, pk=None):
        return Response(self.representar(self.consulta(self.repo()).ejecutar(pk)))

    def escritura(self):
        return [self.repo()]

    def create(self, request):
        entrada = self.entrada(data=request.data)
        entrada.is_valid(raise_exception=True)
        fila = self.alta(*self.escritura()).ejecutar(entrada.validated_data)
        return Response(self.representar(fila), status=201)

    def partial_update(self, request, pk=None):
        entrada = self.entrada(data=request.data, partial=True)
        entrada.is_valid(raise_exception=True)
        datos = entrada.validated_data
        if "rut" in datos and datos["rut"] != pk:
            raise ValidationError("El RUT identifica al dueño y es inmutable.")
        fila = self.edicion(*self.escritura()).ejecutar(pk, datos)
        return Response(self.representar(fila))

    def destroy(self, request, pk=None):
        self.baja(self.repo()).ejecutar(pk)
        return Response(status=204)

class DuenoViewSet(MaestraViewSet):
    salida = DuenoSalida
    campos, filtro = ("nombre", "email", "rut"), "rut"
    entrada = DuenoEntrada
    repo = staticmethod(di.get_dueno_repository)
    listado, consulta = d.ListarDuenosUseCase, d.ObtenerDuenoUseCase
    alta, edicion, baja = d.CrearDuenoUseCase, d.ActualizarDuenoUseCase, d.EliminarDuenoUseCase

class MascotaViewSet(MaestraViewSet):
    lookup_value_regex = "[0-9]+"
    salida = MascotaSalida
    campos, filtro = ("nombre", "raza"), "especie"
    entrada = MascotaEntrada
    repo = staticmethod(di.get_mascota_repository)
    listado, consulta = m.ListarMascotasUseCase, m.ObtenerMascotaUseCase
    alta, edicion, baja = m.CrearMascotaUseCase, m.ActualizarMascotaUseCase, m.EliminarMascotaUseCase
    def escritura(self):
        return [self.repo(), di.get_dueno_repository()]

class ServicioViewSet(MaestraViewSet):
    lookup_value_regex = "[0-9]+"
    salida = ServicioSalida
    campos, filtro = ("nombre", "codigo"), "activo"
    entrada = ServicioEntrada
    repo = staticmethod(di.get_servicio_repository)
    listado, consulta = s.ListarServiciosUseCase, s.ObtenerServicioUseCase
    alta, edicion, baja = s.CrearServicioUseCase, s.ActualizarServicioUseCase, s.EliminarServicioUseCase
