from rest_framework import serializers as s
from veterinaria.domain.entities.mascota import ESPECIES, SEXOS
from veterinaria.domain.entities.atencion import ESTADOS_ATENCION

import re
from django.utils import timezone


def validar_rut(valor):
    rut = valor.replace(".", "").upper()
    if not re.fullmatch(r"[1-9][0-9]{6,7}-[0-9K]", rut):
        raise s.ValidationError("Usa el formato 12345678-5.")
    cuerpo, dv = rut.split("-")
    suma = sum(int(n) * (2 + i % 6)
               for i, n in enumerate(reversed(cuerpo)))
    if "0123456789K"[(11 - suma % 11) % 11] != dv:
        raise s.ValidationError("Dígito verificador incorrecto.")
    return rut


class DuenoEntrada(s.Serializer):
    rut = s.CharField(max_length=12)
    validate_rut = staticmethod(validar_rut)
    nombre = s.CharField(max_length=100)
    telefono = s.CharField(max_length=20, required=False)
    email = s.EmailField(max_length=100, required=False)
    direccion = s.CharField(max_length=150, required=False)

class MascotaEntrada(s.Serializer):
    rut_dueno = s.CharField(max_length=12)
    validate_rut_dueno = staticmethod(validar_rut)
    nombre = s.CharField(max_length=80)
    especie = s.ChoiceField(choices=ESPECIES)
    raza = s.CharField(max_length=60, required=False)
    fecha_nacimiento = s.DateField(required=False)
    sexo = s.ChoiceField(choices=SEXOS, required=False)
    activo = s.BooleanField(required=False)

    def validate_fecha_nacimiento(self, fecha):
        if fecha > timezone.localdate():
            raise s.ValidationError("La fecha no puede ser futura.")
        return fecha


class ServicioEntrada(s.Serializer):
    codigo = s.RegexField(r"^[A-Za-z0-9-]{1,10}$")
    nombre = s.CharField(max_length=100)
    descripcion = s.CharField(max_length=200, required=False)
    precio = s.DecimalField(max_digits=10, decimal_places=2, min_value=0)
    activo = s.BooleanField(required=False)

class LineaEntrada(s.Serializer):
    servicio_id = s.IntegerField(min_value=1)
    cantidad = s.IntegerField(min_value=1, max_value=99999999999)

class AtencionEntrada(s.Serializer):
    mascota_id = s.IntegerField(min_value=1)
    motivo = s.CharField(max_length=200)
    diagnostico = s.CharField(max_length=500, required=False)
    fecha = s.DateTimeField()
    detalles = LineaEntrada(many=True, allow_empty=False)

class EstadoEntrada(s.Serializer):
    estado = s.ChoiceField(choices=ESTADOS_ATENCION)