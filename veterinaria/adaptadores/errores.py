from django.db import IntegrityError, DataError
from rest_framework.response import Response
from rest_framework.views import exception_handler
from veterinaria.application.exceptions import (
    NoEncontradoError, ReglaNegocioError, DuplicadoError,
)

def responder(exc, context):
    if isinstance(exc, NoEncontradoError):
        return Response({"detail": str(exc)}, status=404)
    if isinstance(exc, (DuplicadoError, ReglaNegocioError)):
        return Response({"detail": str(exc)}, status=409)
    if isinstance(exc, IntegrityError):
        return Response({"detail": "Conflicto de integridad."}, status=409)
    if isinstance(exc, DataError):
        return Response({"detail": "Valor fuera de rango."}, status=400)
    return exception_handler(exc, context)
