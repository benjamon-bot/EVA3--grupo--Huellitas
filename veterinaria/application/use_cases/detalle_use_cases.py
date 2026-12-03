from veterinaria.application.exceptions import PrecioDetalleInvalidoError
from veterinaria.application.exceptions import AtencionSinDetallesError, DuplicadoError, ReglaNegocioError
from veterinaria.application.use_cases.atencion_use_cases import ObtenerAtencionUseCase, _crear_detalle

class ReemplazarDetalles:
    def __init__(self, atenciones, servicios):
        self.atenciones = atenciones
        self.servicios = servicios

    def ejecutar(self, pk, lineas):
        atencion = ObtenerAtencionUseCase(self.atenciones).ejecutar(pk)
        if atencion.estado != "AGENDADA":
            raise ReglaNegocioError("Solo se editan líneas de una atención agendada.")
        if not lineas:
            raise AtencionSinDetallesError("Debe quedar al menos un servicio.")
        ids = [fila["servicio_id"] for fila in lineas]
        if len(set(ids)) != len(ids):
            raise DuplicadoError("Usa una sola línea por servicio.")
        atencion.detalles = [_crear_detalle(fila, self.servicios) for fila in lineas]
        atencion.recalcular_total()
        if atencion.total >= 10**10:
            raise PrecioDetalleInvalidoError("El total excede la capacidad de Oracle.")
        return self.atenciones.reemplazar_detalles(atencion)
