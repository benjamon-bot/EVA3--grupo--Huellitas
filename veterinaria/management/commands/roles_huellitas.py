from getpass import getpass
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.password_validation import validate_password
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.core.exceptions import ValidationError
from veterinaria.infrastructure.models import (
    AtencionModel, DuenoModel, MascotaModel, ServicioModel,
)
from veterinaria.admin import LineaConsulta

class Command(BaseCommand):
    help = "Prepara grupos y cuentas de demostración en SQLite."

    @transaction.atomic
    def handle(self, *args, **options):
        for rol in ("veterinario", "recepcion"):
            grupo, _ = Group.objects.get_or_create(name=rol)
            permisos = []
            for modelo in (DuenoModel, MascotaModel, ServicioModel,
                           AtencionModel, LineaConsulta):
                tipo = ContentType.objects.get_for_model(modelo)
                acciones = ["view"]
                if rol == "veterinario" and modelo in (DuenoModel, MascotaModel, ServicioModel):
                    acciones += ["add", "change", "delete"]
                for accion in acciones:
                    codigo = f"{accion}_{tipo.model}"
                    permiso, _ = Permission.objects.get_or_create(
                        content_type=tipo, codename=codigo,
                        defaults={"name": f"{accion} {tipo.model}"})
                    permisos.append(permiso)
            grupo.permissions.set(permisos)
            nombre = f"demo_{rol}"
            usuario, nuevo = get_user_model().objects.get_or_create(username=nombre)
            if nuevo:
                clave = getpass(f"Contraseña local para {nombre}: ")
                try:
                    validate_password(clave, usuario)
                except ValidationError as exc:
                    raise CommandError(" ".join(exc.messages))
                usuario.set_password(clave)
            usuario.is_staff = True
            usuario.save()
            usuario.groups.set([grupo])
            self.stdout.write(f"{nombre} -> {rol}")
