from django.db import transaction
from veterinaria.application.exceptions import CambioEstadoInvalidoError, AtencionDuplicadaError
from veterinaria.infrastructure.models.mascota import MascotaModel

from veterinaria.domain.entities.atencion import Atencion
from veterinaria.domain.entities.detalle_atencion import DetalleAtencion
from veterinaria.domain.repositories.atencion_repository import AtencionRepository
from veterinaria.infrastructure.models.atencion import AtencionModel
from veterinaria.infrastructure.models.detalle_atencion import DetalleAtencionModel

DB = "negocio"


def _detalle(modelo):
    return DetalleAtencion(
        atencion_id=modelo.atencion_id,
        servicio_id=modelo.servicio_id,
        cantidad=modelo.cantidad,
        precio_unitario=modelo.precio_unitario,
    )


def _atencion(modelo, detalles_repo):
    return Atencion(
        id=modelo.id,
        mascota_id=modelo.mascota_id,
        fecha=modelo.fecha,
        motivo=modelo.motivo,
        diagnostico=modelo.diagnostico,
        total=modelo.total,
        estado=modelo.estado,
        detalles=detalles_repo.listar_por_atencion(modelo.id),
    )

class DjangoAtencionRepository(AtencionRepository):
    def listar(self):
        modelos = AtencionModel.objects.using(DB).order_by("-fecha")
        return [_atencion(modelo, self.detalles) for modelo in modelos]

    def obtener_por_id(self, atencion_id):
        modelo = AtencionModel.objects.using(DB).filter(
            id=atencion_id
        ).first()
        return _atencion(modelo, self.detalles) if modelo else None

    def existe_agendada_en_fecha(self, mascota_id, fecha):
        return AtencionModel.objects.using(DB).filter(
            mascota_id=mascota_id,
            estado="AGENDADA",
            fecha__date=fecha,
        ).exists()

    def registrar(self, atencion):
        with transaction.atomic(using=DB):
            MascotaModel.objects.using(DB).select_for_update().get(id=atencion.mascota_id)
            if self.existe_agendada_en_fecha(atencion.mascota_id, atencion.fecha.date()):
                raise AtencionDuplicadaError("La mascota ya tiene una atención ese día.")
            valores = {
                "mascota_id": atencion.mascota_id,
                "motivo": atencion.motivo,
                "diagnostico": atencion.diagnostico,
                "total": atencion.total,
                "estado": atencion.estado,
            }
            if atencion.fecha is not None:
                valores["fecha"] = atencion.fecha

            cabecera = AtencionModel.objects.using(DB).create(**valores)

            for detalle in atencion.detalles:
                detalle.atencion_id = cabecera.id
                self.detalles.guardar(detalle)

            cabecera.refresh_from_db(using=DB)

        return self.obtener_por_id(cabecera.id)

    def actualizar(self, atencion):
        AtencionModel.objects.using(DB).filter(id=atencion.id).update(
            motivo=atencion.motivo,
            diagnostico=atencion.diagnostico,
        )
        return self.obtener_por_id(atencion.id)

    def cambiar_estado(self, atencion, nuevo_estado):
        cambios = AtencionModel.objects.using(DB).filter(id=atencion.id, estado=atencion.estado).update(
            estado=nuevo_estado
        )
        if not cambios:
            raise CambioEstadoInvalidoError("El estado ya cambió. Actualiza la consulta.")
        return self.obtener_por_id(atencion.id)

    def eliminar(self, atencion_id):
        with transaction.atomic(using=DB):
            cabecera = AtencionModel.objects.using(DB).select_for_update().filter(id=atencion_id).first()
            if cabecera is None or cabecera.estado != "AGENDADA":
                raise CambioEstadoInvalidoError("Solo se elimina una atención agendada.")
            self.detalles.eliminar_por_atencion(atencion_id)
            borrados, _ = AtencionModel.objects.using(DB).filter(
                id=atencion_id
            ).delete()
        return borrados > 0

    def reemplazar_detalles(self, atencion):
        with transaction.atomic(using=DB):
            cabecera = AtencionModel.objects.using(DB).select_for_update().get(
                id=atencion.id
            )
            if cabecera.estado != "AGENDADA":
                raise CambioEstadoInvalidoError(
                    "La atención ya cambió de estado."
                )
            self.detalles.eliminar_por_atencion(atencion.id)
            for item in atencion.detalles:
                item.atencion_id = atencion.id
                self.detalles.guardar(item)
            cabecera.total = atencion.total
            cabecera.save(using=DB, update_fields=["total"])
            return self.obtener_por_id(atencion.id)

    def __init__(self, detalles):
        self.detalles = detalles