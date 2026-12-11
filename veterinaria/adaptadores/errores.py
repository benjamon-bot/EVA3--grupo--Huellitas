from django.db import IntegrityError, DataError
from rest_framework.response import Response
from rest_framework.views import exception_handler
from veterinaria.application.exceptions import (
    NoEncontradoError, ReglaNegocioError, DuplicadoError,
)


def responder(exc, context):
    def fallo(texto, codigo):
        return Response({"mensaje": texto, "errores": {}}, status=codigo)

    if isinstance(exc, NoEncontradoError):
        return fallo(str(exc), 404)
    if isinstance(exc, (DuplicadoError, ReglaNegocioError)):
        return fallo(str(exc), 409)
    if isinstance(exc, IntegrityError):
        return fallo("Conflicto de integridad.", 409)
    if isinstance(exc, DataError):
        return fallo("Valor fuera de rango.", 400)
    respuesta = exception_handler(exc, context)
    if respuesta is None:
        return None
    datos = respuesta.data
    if isinstance(datos, dict) and "detail" in datos:
        mensaje, campos = str(datos["detail"]), {}
    else:
        mensaje = "Revisa los campos enviados."
        campos = datos if isinstance(datos, dict) else {"general": datos}
    respuesta.data = {"mensaje": mensaje, "errores": campos}
    return respuesta