
# Huellitas – Clínica veterinaria (G02)

Proyecto Final Back End, INACAP 2026. API con arquitectura hexagonal usando Django 5.2, Django REST Framework y Oracle 26ai (FreeSQL).

## Requisitos

Python 3.12 o superior, Git, una cuenta en FreeSQL y (opcional) SQL Developer.

## Instalación desde cero

1. Clonar el repositorio y crear el entorno virtual:

```powershell
git clone URL-DEL-REPOSITORIO
cd NOMBRE-DE-LA-CARPETA
python -m venv entorno
./entorno/Scripts/Activate.ps1
pip install -r requirements.txt
```

Si PowerShell bloquea la activación, ejecutar `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y repetir.

2. Crear el archivo `.env` **copiando** el ejemplo (no renombrarlo):

```powershell
copy .env.example .env
```

Completar `SECRET_KEY`, `DB_SERVICE`, `DB_USER` y `DB_PASSWORD` con los datos propios. Para desarrollo local poner `DEBUG=true`. El `.env` nunca se sube al repositorio.

3. Crear las tablas en el esquema Oracle propio, ejecutando en este orden `sql/01_crear_tablas.sql` y luego `sql/02_datos_ejemplo.sql`. Atención: el script 01 borra las tablas anteriores.

4. Probar la conexión a Oracle:

```powershell
python manage.py check --database negocio
```

5. Crear la base interna de Django (SQLite) y el superusuario:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

6. Crear los grupos (roles) y los usuarios de prueba. El comando pide una contraseña local para cada usuario:

```powershell
python manage.py roles_huellitas
```

7. Levantar el servidor:

```powershell
python manage.py runserver
```

Panel de administración: http://127.0.0.1:8000/admin/ · API: http://127.0.0.1:8000/api/

## Usuarios de prueba

| Usuario | Rol (grupo) | Qué puede hacer |
|---|---|---|
| superusuario (el que cree cada integrante) | superusuario | Todo |
| demo_veterinario | veterinario | Todo |
| demo_recepcion | recepcion | Ver todo, crear y editar dueños y mascotas, agendar atenciones, cobrar y cancelar. No elimina, no cambia servicios ni precios, no marca atenciones como realizadas |

Las contraseñas de los usuarios demo son las que cada integrante escribe al ejecutar `roles_huellitas`; no se guardan en el repositorio.

## Arquitectura

Cuatro capas, con las importaciones apuntando hacia el centro: `domain` (entidades y puertos), `application` (casos de uso y excepciones de negocio), `infrastructure` (modelos Django, repositorios y `di.py`) y `adaptadores` (vistas, serializers, permisos y traducción de errores a HTTP). Las tablas del negocio viven en Oracle con modelos `managed = False`; lo interno de Django (usuarios, tokens, sesiones) vive en SQLite, separado por un router.

## Reglas de negocio

- **R1:** una mascota no puede tener dos atenciones AGENDADAS el mismo día (el día se calcula en hora de Chile y se revisa bloqueando la fila de la mascota para evitar carreras).
- **R2:** solo se agregan servicios activos, y el total de la atención se recalcula siempre desde el detalle.
- **R3:** no se elimina un dueño que tiene mascotas ni una mascota que tiene atenciones.

Estados de la atención: AGENDADA → REALIZADA → PAGADA, y AGENDADA → CANCELADA. Solo se puede eliminar una atención en estado AGENDADA.

## Endpoints principales

| Método y ruta | Descripción |
|---|---|
| GET /api/auth/csrf/ | Entrega el token CSRF |
| POST /api/auth/login/ | Inicia sesión (cookie HttpOnly) |
| GET /api/auth/me/ | Usuario y roles de la sesión |
| POST /api/auth/logout/ | Cierra sesión |
| /api/duenos/, /api/mascotas/, /api/servicios/ | CRUD de las entidades maestras |
| /api/atenciones/ | Listar, ver, crear (con detalle) y eliminar atenciones |
| PATCH /api/atenciones/ID/estado/ | Cambiar el estado |
| GET y PUT /api/atenciones/ID/detalles/ | Ver o reemplazar las líneas de detalle |

