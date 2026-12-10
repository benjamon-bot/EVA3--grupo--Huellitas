from rest_framework import serializers as s


class DuenoSalida(s.Serializer):
    rut = s.CharField()
    nombre = s.CharField()
    telefono = s.CharField(allow_null=True)
    email = s.EmailField(allow_null=True)
    direccion = s.CharField(allow_null=True)
    fecha_registro = s.DateTimeField(allow_null=True)


class MascotaSalida(s.Serializer):
    id = s.IntegerField()
    nombre = s.CharField()
    especie = s.CharField()
    raza = s.CharField(allow_null=True)
    fecha_nacimiento = s.DateField(allow_null=True)
    sexo = s.CharField(allow_null=True)
    activo = s.BooleanField()
    rut_dueno = s.CharField()
    dueno = s.SerializerMethodField()

    def get_dueno(self, obj):
        return self.context["duenos"].get(obj.rut_dueno)


class ServicioSalida(s.Serializer):
    id = s.IntegerField()
    codigo = s.CharField()
    nombre = s.CharField()
    descripcion = s.CharField(allow_null=True)
    precio = s.DecimalField(max_digits=10, decimal_places=2)
    activo = s.BooleanField()


class LineaSalida(s.Serializer):
    atencion_id = s.IntegerField(allow_null=True)
    servicio_id = s.IntegerField()
    servicio = s.SerializerMethodField()
    cantidad = s.IntegerField()
    precio_unitario = s.DecimalField(max_digits=10, decimal_places=2)
    subtotal = s.DecimalField(max_digits=12, decimal_places=2)

    def get_servicio(self, obj):
        return self.context["servicios"].get(obj.servicio_id)


class AtencionSalida(s.Serializer):
    id = s.IntegerField()
    fecha = s.DateTimeField()
    motivo = s.CharField()
    diagnostico = s.CharField(allow_null=True)
    estado = s.CharField()
    mascota_id = s.IntegerField()
    mascota = s.SerializerMethodField()
    dueno = s.SerializerMethodField()
    total = s.DecimalField(max_digits=12, decimal_places=2)
    detalles = LineaSalida(many=True)

    def get_mascota(self, obj):
        return self.context["mascotas"][obj.mascota_id].nombre

    def get_dueno(self, obj):
        mascota = self.context["mascotas"][obj.mascota_id]
        return self.context["duenos"].get(mascota.rut_dueno)
