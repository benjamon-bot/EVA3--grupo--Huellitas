from collections import defaultdict
from decimal import Decimal
from zoneinfo import ZoneInfo


class IngresosPorServicio:
    def __init__(self, atenciones, servicios):
        self.atenciones = atenciones
        self.servicios = servicios

    def ejecutar(self, desde, hasta):
        zona = ZoneInfo("America/Santiago")
        montos = defaultdict(Decimal)
        for atencion in self.atenciones.listar():
            if atencion.estado != "PAGADA":
                continue
            dia = atencion.fecha.astimezone(zona).date()
            if desde <= dia <= hasta:
                for linea in atencion.detalles:
                    montos[linea.servicio_id] += linea.subtotal

        nombres = {s.id: s.nombre for s in self.servicios.listar()}
        return [
            {"servicio_id": clave, "servicio": nombres[clave],
             "ingresos": format(montos[clave], ".2f")}
            for clave in sorted(montos)
        ]
