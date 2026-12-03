from rest_framework import serializers as s
from veterinaria.domain.entities.mascota import ESPECIES, SEXOS
from veterinaria.domain.entities.atencion import ESTADOS_ATENCION

class DuenoEntrada(s.Serializer):
    rut = s.CharField(max_length=12)
    nombre = s.CharField(max_length=100)
    telefono = s.CharField(max_length=20, required=False)
    email = s.EmailField(max_length=100, required=False)
    direccion = s.CharField(max_length=150, required=False)

class MascotaEntrada(s.Serializer):
    rut_dueno = s.CharField(max_length=12)
    nombre = s.CharField(max_length=80)
    especie = s.ChoiceField(choices=ESPECIES)
    raza = s.CharField(max_length=60, required=False)
    fecha_nacimiento = s.DateField(required=False)
    sexo = s.ChoiceField(choices=SEXOS, required=False)
    activo = s.BooleanField(required=False)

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
