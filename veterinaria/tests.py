from datetime import datetime
from decimal import Decimal
from unittest.mock import Mock
from django.test import SimpleTestCase

from veterinaria.application.exceptions import (
    AtencionDuplicadaError,
    CambioEstadoInvalidoError,
    PrecioServicioInvalidoError,
    ServicioDuplicadoError,
    ServicioEnUsoError,
)

from veterinaria.application.use_cases.atencion_use_cases import (
    CambiarEstadoAtencionUseCase,
    CrearAtencionUseCase,
    ObtenerAtencionUseCase,
)

from veterinaria.application.use_cases.servicio_use_cases import (
    CrearServicioUseCase,
    EliminarServicioUseCase,
)

from veterinaria.domain.entities.servicio import Servicio
from veterinaria.domain.entities.detalle_atencion import DetalleAtencion

from veterinaria.infrastructure.di import (
    get_atencion_repository,
    get_mascota_repository,
    get_servicio_repository,
)



def ejecutar_pruebas_semana3(mascota_id, servicio_id):
    atenciones = get_atencion_repository()
    mascotas = get_mascota_repository()
    servicios = get_servicio_repository()

    crear = CrearAtencionUseCase(atenciones, mascotas, servicios)
    datos = {
        "mascota_id": mascota_id,
        "fecha": datetime.now(),
        "motivo": "Control general",
        "detalles": [{"servicio_id": servicio_id, "cantidad": 1}],
    }

    creada = crear.ejecutar(datos)
    print("CREADA:", creada)
    print("TOTAL:", creada.total)

    consultada = ObtenerAtencionUseCase(atenciones).ejecutar(creada.id)
    print("DETALLES:", consultada.detalles)

    try:
        crear.ejecutar(datos)
    except AtencionDuplicadaError as error:
        print("R1 CORRECTA:", error)

    cambiar = CambiarEstadoAtencionUseCase(atenciones)
    print("REALIZADA:", cambiar.ejecutar(creada.id, "REALIZADA").estado)
    print("PAGADA:", cambiar.ejecutar(creada.id, "PAGADA").estado)

    try:
        cambiar.ejecutar(creada.id, "AGENDADA")
    except CambioEstadoInvalidoError as error:
        print("TRANSICIÓN BLOQUEADA:", error)


class ServicioTests(SimpleTestCase):

    def setUp(self):
        self.repo = Mock()
        self.repo.existe_nombre.return_value = False
        self.repo.existe_codigo.return_value = False
        self.repo.guardar.side_effect = lambda servicio: servicio

        self.datos = {
            "codigo": "S099",
            "nombre": "Consulta de prueba",
            "precio": 20000,
            "activo": True,
        }

    def test_crear_servicio(self):
        caso = CrearServicioUseCase(self.repo)
        servicio = caso.ejecutar(self.datos)

        self.assertEqual(servicio.codigo, "S099")
        self.assertEqual(servicio.precio, Decimal("20000"))

    def test_precio_negativo(self):
        self.datos["precio"] = -100

        with self.assertRaises(PrecioServicioInvalidoError):
            CrearServicioUseCase(self.repo).ejecutar(
                self.datos
            )

    def test_codigo_duplicado(self):
        self.repo.existe_codigo.return_value = True

        with self.assertRaises(ServicioDuplicadoError):
            CrearServicioUseCase(self.repo).ejecutar(
                self.datos
            )

    def test_eliminar_servicio_en_uso(self):
        self.repo.obtener_por_id.return_value = Servicio(
            id=1,
            codigo="S001",
            nombre="Consulta general",
            precio=Decimal("20000"),
        )

        self.repo.esta_en_uso.return_value = True

        with self.assertRaises(ServicioEnUsoError):
            EliminarServicioUseCase(self.repo).ejecutar(1)

        self.repo.eliminar.assert_not_called()


class DetalleTests(SimpleTestCase):

    def test_calcular_subtotal(self):
        detalle = DetalleAtencion(
            servicio_id=1,
            cantidad=3,
            precio_unitario=Decimal("15000"),
        )

        self.assertEqual(
            detalle.subtotal,
            Decimal("45000")
        )