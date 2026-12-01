"""Ejecutar desde manage.py shell en el esquema de práctica con la carga inicial."""
from datetime import datetime, timedelta
from unittest.mock import patch
from uuid import uuid4
from zoneinfo import ZoneInfo
from django.db import transaction
from django.db.models.query import QuerySet
from veterinaria.application.use_cases.atencion_use_cases import CrearAtencionUseCase
from veterinaria.infrastructure import di
from veterinaria.infrastructure.models import AtencionModel, DetalleAtencionModel

def comprobar_rollback():
    repo = di.get_atencion_repository()
    mascotas = di.get_mascota_repository()
    servicios = di.get_servicio_repository()
    mascota = mascotas.listar()[0]
    activos = [s for s in servicios.listar() if s.activo][:2]
    assert len(activos) == 2, "Carga dos servicios activos antes del ensayo."
    fecha = datetime.now(ZoneInfo("America/Santiago")) + timedelta(days=7)
    while repo.existe_agendada_en_fecha(mascota.id, fecha.date()):
        fecha += timedelta(days=1)
    marca = "ensayo-" + uuid4().hex
    ids = []
    crear_real = QuerySet.create

    def crear_con_falla(query, **valores):
        if query.model is DetalleAtencionModel:
            ids.append(valores["atencion_id"])
            if len(ids) == 2:
                raise RuntimeError("Fallo controlado en la segunda línea")
        return crear_real(query, **valores)

    datos = {"mascota_id": mascota.id, "motivo": marca, "fecha": fecha,
             "detalles": [{"servicio_id": s.id, "cantidad": 1} for s in activos]}
    with transaction.atomic(using="negocio"):
        try:
            with patch.object(QuerySet, "create", crear_con_falla):
                CrearAtencionUseCase(repo, mascotas, servicios).ejecutar(datos)
        except RuntimeError as error:
            assert str(error) == "Fallo controlado en la segunda línea"
        assert len(ids) == 2, "La prueba debe llegar a la segunda inserción."
        assert not AtencionModel.objects.using("negocio").filter(motivo=marca).exists()
        assert not DetalleAtencionModel.objects.using("negocio").filter(atencion_id=ids[0]).exists()
        print("Rollback confirmado: 0 cabeceras y 0 líneas de este ensayo.")
        transaction.set_rollback(True, using="negocio")

comprobar_rollback()
