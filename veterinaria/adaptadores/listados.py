from rest_framework.pagination import PageNumberPagination
from veterinaria.infrastructure import di
from .serializers.salidas import MascotaSalida, AtencionSalida


class Pagina(PageNumberPagination):
    page_size = 5
    page_size_query_param = "tamano"
    max_page_size = 50


def contexto(tipo):
    datos = {}
    if tipo in (MascotaSalida, AtencionSalida):
        datos["duenos"] = {
            d.rut: d.nombre for d in di.get_dueno_repository().listar()
        }
    if tipo is AtencionSalida:
        datos["mascotas"] = {
            m.id: m for m in di.get_mascota_repository().listar()
        }
        datos["servicios"] = {
            s.id: s.nombre for s in di.get_servicio_repository().listar()
        }
    return datos


def pagina(request, filas, tipo, campos, filtro):
    params = request.query_params
    texto = params.get("buscar", "").strip().casefold()
    valor = params.get(filtro, "").strip().casefold()
    if texto:
        filas = [f for f in filas if any(
            texto in str(getattr(f, c) or "").casefold() for c in campos
        )]
    if valor:
        filas = [f for f in filas
                 if str(getattr(f, filtro)).casefold() == valor]
    paginador = Pagina()
    lote = paginador.paginate_queryset(filas, request)
    salida = tipo(lote, many=True, context=contexto(tipo))
    return paginador.get_paginated_response(salida.data)
