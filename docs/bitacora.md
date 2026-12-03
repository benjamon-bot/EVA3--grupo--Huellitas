# Bitácora – Huellitas (G02)
 
Cada integrante escribe solo su propia sección, a partir de sus propios commits.
 
---
 
## Semana 1 – Diseño, base de datos y conexión
 
### Benja
 
- **Qué hice:** Creé las 5 tablas de Oracle (duenos, mascotas, servicios, atenciones y detalle_atencion) con sus restricciones, y el script de datos de ejemplo. Configuré las dos bases de datos (SQLite y Oracle) con su router y probé la conexión.
- **Archivos:** `sql/01_crear_tablas.sql`, `sql/02_datos_ejemplo.sql`, `veterinaria_project/settings.py`, `veterinaria_project/routers.py`.
- **Problema y cómo lo resolví:** En este commit se subieron por error archivos compilados (`.pyc` de la carpeta `__pycache__`). Queda pendiente sacarlos del repositorio con `git rm --cached`.
- **Próxima semana:** Entidades de dominio, puertos, casos de uso, modelos y repositorios de las entidades maestras.
- **IA:** No usé IA.
 
### Integrante 2
 
(cada uno escribe su sección)
 
### Integrante 3
 
(cada uno escribe su sección)
 
---
 
## Semana 2 – Capas hexagonales de las entidades maestras
 
### Benja
 
- **Qué hice:** Programé la entidad **servicios** en todas sus capas: entidad de dominio, puerto del repositorio, casos de uso, modelo y repositorio. Agregué también la entidad de dominio y el modelo de **detalle_atencion**, y creé el contenedor de dependencias `di.py`.
- **Archivos:** `veterinaria/domain/entities/servicio.py`, `veterinaria/domain/entities/detalle_atencion.py`, `veterinaria/domain/repositories/servicio_repository.py`, `veterinaria/application/use_cases/servicio_use_cases.py`, `veterinaria/infrastructure/models/servicio.py`, `veterinaria/infrastructure/models/detalle_atencion.py`, `veterinaria/infrastructure/repositories/servicio_repository.py`, `veterinaria/infrastructure/di.py`.
- **Problema y cómo lo resolví:** Di el CRUD por terminado, pero tenía errores que no había visto. Los fui corrigiendo en las semanas 3 y 4.
- **Próxima semana:** Repositorio del detalle de atención, pruebas de las reglas de negocio y autenticación.
- **IA:** No usé IA.
 
### Integrante 2
 
(cada uno escribe su sección)
 
### Integrante 3
 
(cada uno escribe su sección)
 
---
 
## Semana 3 – Entidad principal, reglas de negocio y seguridad
 
### Benja
 
**Commit 3 de Benja** (6964767)
 
- **Qué hice:** Agregué el puerto y el repositorio de **detalle_atencion**, actualicé `di.py` y creé un archivo de pruebas de las reglas de negocio.
- **Archivos:** `veterinaria/domain/repositories/detalle_atencion_repository.py`, `veterinaria/infrastructure/repositories/detalle_atencion_repository.py`, `veterinaria/infrastructure/di.py`, `veterinaria/test_semana3.py`.
 
**Commit 3 de Benja (2)** (e711001)
 
- **Qué hice:** Eliminé `test_semana3.py` y dejé las pruebas en `veterinaria/tests.py`. Agregué el login, logout y «quién soy» de la API con el token en cookie HttpOnly y CSRF.
- **Archivos:** `veterinaria/test_semana3.py` (eliminado), `veterinaria/tests.py`, `veterinaria_project/autentication.py`, `veterinaria_project/auth_views.py`.
 
- **Problema y cómo lo resolví:** El archivo de autenticación quedó con el nombre mal escrito (`autentication.py`) y no coincidía con las importaciones de `settings.py` y `auth_views.py`. Lo corregí en la semana 4. En el segundo commit también corregí errores que no había visto en otros archivos.
- **Próxima semana:** Dejar el backEnd terminado y corregir observaciones.
- **IA:** No usé IA.
 
### Integrante 2
 
(cada uno escribe su sección)
 
### Integrante 3
 
(cada uno escribe su sección)
 
---
 
## Semana 4 – Revisión del backEnd terminado
 
### Benja
 
**Commit 4 de Benja** (d6acc71)
 
- **Qué hice:** Agregué los casos de uso del detalle de atención y corregí errores en 12 archivos: los scripts SQL, el panel de administración, los casos de uso de atención y de servicio, la entidad servicio, y los repositorios y modelo de atención y servicio.
- **Archivos:** `sql/01_crear_tablas.sql`, `sql/02_datos_ejemplo.sql`, `veterinaria/admin.py`, `veterinaria/application/use_cases/detalle_use_cases.py` (nuevo), `atencion_use_cases.py`, `servicio_use_cases.py`, `veterinaria/domain/entities/servicio.py`, los repositorios de atención y servicio (dominio e infraestructura) y el modelo de servicio.
 
**Commit 4 de Benja (2)** (973b760)
 
- **Qué hice:** Creé `docs/bitacora.md`.
 
**Commit 4 de Benja (3)** (ec7552f)
 
- **Qué hice:** Corregí errores de estructura que impedían arrancar el proyecto: renombré `autentication.py` a `autenticacion.py`, moví `entradas.py` a `adaptadores/serializers/`, vacié `infrastructure/__init__.py` (tenía importaciones inválidas), agregué los `__init__.py` de `management/` y `management/commands/`, y ajusté `.env.example` y `views/muestras.py`.
- **Archivos:** `veterinaria_project/autenticacion.py`, `veterinaria/adaptadores/serializers/entradas.py`, `veterinaria/infrastructure/__init__.py`, `veterinaria/management/__init__.py`, `veterinaria/management/commands/__init__.py`, `.env.example`, `veterinaria/adaptadores/views/muestras.py`.
- **Problema y cómo lo resolví:** El proyecto no arrancaba porque los nombres de algunos archivos no coincidían con las importaciones (`autentication` contra `autenticacion`, `entradas.py` fuera de `serializers/`) y porque `infrastructure/__init__.py` importaba módulos que no estaban ahí. Lo resolví renombrando y moviendo los archivos y vaciando ese `__init__.py`.
- **Pendiente:** Diccionario de datos y modelo ER: a cargo de mis compañeros.
 
**Commit 4 de Benja (4)**
 
- **Qué hice:** Dejé el proyecto instalable y listo para arrancar: renombré `views/muestras.py` a `maestras.py` (la clase base es `maestraViewSet`: «maestras» por las entidades maestras dueños, mascotas y servicios), completé `.env.example` con `SECRET_KEY` y `DEBUG`, reescribí el README, amplié los datos de ejemplo y ajusté los permisos del rol recepción. Actualicé la bitácora.
- **Archivos:** `.env.example`, `README.md`, `sql/02_datos_ejemplo.sql`, `veterinaria/adaptadores/views/maestras.py` (antes `muestras.py`), `veterinaria/adaptadores/permisos.py`, `docs/bitacora.md`.
- **Cambio en `permisos.py`:** El rol recepción ahora puede crear y editar dueños y mascotas, y cancelar atenciones, además de agendar y cobrar. Lo hice porque la pauta dice que recepción «agenda y cobra», y para agendar a un cliente nuevo tiene que poder registrarlo. Sigue sin poder eliminar, cambiar servicios (precios) ni marcar atenciones como realizadas.
- **Problema y cómo lo resolví:** Había renombrado el archivo a `muestras.py` sin saber que «maestras» viene de la pauta (entidades maestras, en contraste con la entidad principal). Como `urls.py` importaba `maestras`, el proyecto no arrancaba. Lo resolví devolviendo el nombre `maestras.py`.
- **Verificación:** `python manage.py check` sin errores, y la instalación desde cero con `.env.example` funciona.
- **Próxima semana:** API REST completa (Semana 5).
- **IA:** Usé Claude para revisar el repositorio contra la pauta de las semanas 1 a 4 y para preparar la defensa. Me señaló los errores de nombres de archivos y del `.env.example`; los corregí yo en el repositorio.

**Commit 4 de Benja (5)**

- **Qué hice:** Saqué del repositorio los archivos compilados `.pyc` (carpetas `__pycache__`) que se habían subido por error desde la semana 1. El `.gitignore` ya los excluye.
- **Archivos:** archivos `.pyc` de `veterinaria/` y `veterinaria_project/` (eliminados).
- **Problema y cómo lo resolví:** `git` no estaba disponible en la terminal (uso GitHub Desktop), así que borré las carpetas `__pycache__` y subí la eliminación como commit.
 
### Integrante 2
 
(cada uno escribe su sección)
 
### Integrante 3
 
(cada uno escribe su sección)
 