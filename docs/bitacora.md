# Bitácora – Huellitas (G02)
 
Cada integrante escribe solo su propia sección, a partir de sus propios commits.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
 
## Semana 1 – Diseño, base de datos y conexión
 
### Benja
 
- **Qué hice:** Creé las 5 tablas de Oracle (duenos, mascotas, servicios, atenciones y detalle_atencion) con sus restricciones, y el script de datos de ejemplo. Configuré las dos bases de datos (SQLite y Oracle) con su router y probé la conexión.

- **Archivos:** `sql/01_crear_tablas.sql`, `sql/02_datos_ejemplo.sql`, `veterinaria_project/settings.py`, `veterinaria_project/routers.py`.

- **Problema y cómo lo resolví:** En este commit se subieron por error archivos compilados (`.pyc` de la carpeta `__pycache__`). Queda pendiente sacarlos del repositorio con `git rm --cached`.

- **Próxima semana:** Entidades de dominio, puertos, casos de uso, modelos y repositorios de las entidades maestras.

- **IA:** No usé IA.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════ 

### Nain

- **Qué hice:** Creé la base del proyecto Django: `manage.py`, `requirements.txt`, el paquete `veterinaria_project` (settings, urls, asgi, wsgi) y la app `veterinaria` con su estructura inicial.

- **Archivos:** `manage.py`, `requirements.txt`, `veterinaria_project/settings.py`, `veterinaria_project/urls.py`, `veterinaria_project/asgi.py`, `veterinaria_project/wsgi.py`, `veterinaria/admin.py`, `veterinaria/apps.py`, `veterinaria/models.py`, `veterinaria/tests.py`, `veterinaria/views.py`.

- **Problema y cómo lo resolví:** En este commit se subieron por error archivos compilados (`.pyc` de `__pycache__`). Los saqué del repositorio en la semana 2.

- **Próxima semana:** Entidad **dueños** en todas sus capas.

- **IA:** [no use IA]

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════ 

### Joaquín

**Mis commits**
- `primer comit villarroel` (`dc25b7d`)
- `segundo comit villarroel` (`a5922f4`) 

- **Qué hice:** En el primer commit creé las carpetas de adaptadores, aplicación, dominio e infraestructura. También preparé los archivos iniciales de SQL, `.env.example` y `.gitignore`. En el segundo commit agregué el README, el diccionario de datos y el modelo entidad–relación de la clínica.

- **Archivos principales:** `.env.example`, `.gitignore`, `sql/01_crear_tablas.sql`, `sql/02_datos_ejemplo.sql`, `README.md`, `docs/diccionario_de_datos.docx` y `docs/modelo_er.png`.

- **Problema y cómo lo resolví:** Al comenzar necesitábamos una estructura común para trabajar los tres. Organicé el código por capas, dejé los scripts de Oracle en `sql/` y reuní el diccionario y el diagrama en `docs/`.

- **Próxima semana:** Completar las instrucciones de instalación y desarrollar el CRUD de mascotas.

- **IA:** No usé IA esta semana.
 
══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

## Semana 2 – Capas hexagonales de las entidades maestras
 
### Benja
 
- **Qué hice:** Programé la entidad **servicios** en todas sus capas: entidad de dominio, puerto del repositorio, casos de uso, modelo y repositorio. Agregué también la entidad de dominio y el modelo de **detalle_atencion**, y creé el contenedor de dependencias `di.py`.

- **Archivos:** `veterinaria/domain/entities/servicio.py`, `veterinaria/domain/entities/detalle_atencion.py`, `veterinaria/domain/repositories/servicio_repository.py`, `veterinaria/application/use_cases/servicio_use_cases.py`, `veterinaria/infrastructure/models/servicio.py`, `veterinaria/infrastructure/models/detalle_atencion.py`, `veterinaria/infrastructure/repositories/servicio_repository.py`, `veterinaria/infrastructure/di.py`.

- **Problema y cómo lo resolví:** Di el CRUD por terminado, pero tenía errores que no había visto. Los fui corrigiendo en las semanas 3 y 4.

- **Próxima semana:** Repositorio del detalle de atención, pruebas de las reglas de negocio y autenticación.

- **IA:** No usé IA.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Nain

- **Qué hice:** Programé la entidad **dueños** en todas sus capas: entidad de dominio, puerto del repositorio, casos de uso (listar, obtener, crear, actualizar y eliminar), modelo y repositorio. Los casos de uso validan que el RUT y el email no se repitan y no dejan eliminar un dueño que tenga mascotas. Creé también `exceptions.py` con las excepciones de la aplicación.

- **Archivos:** `veterinaria/domain/entities/dueno.py`, `veterinaria/domain/repositories/dueno_repository.py`, `veterinaria/application/use_cases/dueno_use_cases.py`, `veterinaria/application/exceptions.py`, `veterinaria/infrastructure/models/dueno.py`, `veterinaria/infrastructure/repositories/dueno_repository.py`, `.env.example`.

- **Problema y cómo lo resolví:** Subí `.env.example` con el usuario y la contraseña reales de la base de datos; lo corregí en la semana 3 dejándolos vacíos. También eliminé los `.pyc` que se habían subido en la semana 1. Además, `tiene_mascotas` depende del modelo de mascotas de un compañero, por eso lo importé dentro del método.

- **Próxima semana:** Casos de uso y reglas de negocio de la atención.

- **IA:** [no use IA]

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Joaquín

**Mis commits**
- `readme` (`607e2e2`)
- `comit 3 villarroel` (`ca5cef1`) 

- **Qué hice:** Actualicé el README con los pasos para activar el entorno en PowerShell, instalar las dependencias y comprobar la conexión con la base `negocio`. Después programé las operaciones para crear, listar, consultar, actualizar y eliminar mascotas. También dejé preparada la base de la entidad Atención.

- **Archivos principales:** `README.md`, `veterinaria/application/use_cases/mascota_use_cases.py`, las entidades y modelos de mascota y atención, y sus repositorios en `veterinaria/infrastructure/repositories/`.

- **Problema y cómo lo resolví:** Para registrar una mascota tenía que comprobar que el dueño existiera. En el caso de uso consulté el repositorio de dueños con el RUT recibido antes de guardar la mascota. También agregué una comprobación para impedir que se elimine una mascota que ya tiene atenciones.

- **Próxima semana:** Completar el repositorio de atenciones para guardar cada visita junto con los servicios realizados.

- **IA:** Usé ChatGPT para comparar mi código con el resultado esperado del manual y entender cómo corregir los errores que encontré.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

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

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Nain

**Commit 3 Nain** 

- **Qué hice:** Programé la entidad principal **atención**. Creé el puerto del repositorio y los casos de uso (listar, obtener, crear, actualizar, cambiar estado y eliminar). En la entidad definí los estados y sus transiciones permitidas y mejoré el cálculo del total. Los casos de uso validan que la mascota exista, que no tenga otra atención agendada el mismo día, que haya al menos un detalle, que el servicio esté activo, que la cantidad sea mayor que cero y que el precio no sea negativo. Solo se puede eliminar una atención en estado AGENDADA. Agregué dos excepciones nuevas y limpié `.env.example`.

- **Archivos:** `veterinaria/application/use_cases/atencion_use_cases.py` (nuevo), `veterinaria/application/use_cases/__init__.py`, `veterinaria/application/exceptions.py`, `veterinaria/domain/entities/atencion.py`, `veterinaria/domain/entities/detalle_atencion.py`, `veterinaria/domain/repositories/atencion_repository.py`, `.env.example`.

- **Problema y cómo lo resolví:** Las credenciales reales de la base de datos habían quedado en `.env.example` desde la semana 2. Las eliminé y dejé las variables vacías.

- **Próxima semana:** Rutas de la API.

- **IA:** [se uso ia solo para verificar que todo este correcto]

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Joaquín

**Mis commits**
- `comit 4 de villarroel` (`fc60672`) 
- `comit 5 de villarroel` (`bf61684`) 

- **Qué hice:** En el primer commit trabajé en la entidad Atención y su repositorio. En el método `registrar` agrupé el guardado de la atención y sus líneas de detalle en una sola transacción. También incorporé la lectura de los servicios al consultar una atención. En el segundo commit configuré el panel de administración. Por ejemplo, en el listado de mascotas agregué la búsqueda por nombre y los filtros por especie, sexo y estado activo.

- **Archivos principales:** `veterinaria/domain/entities/atencion.py`, `veterinaria/domain/repositories/atencion_repository.py`, `veterinaria/infrastructure/__init__.py`, `veterinaria/infrastructure/repositories/atencion_repository.py` y `veterinaria/admin.py`.

- **Problema y cómo lo resolví:** Una visita se guarda en dos tablas: `atenciones` contiene los datos de la visita y `detalle_atencion` contiene los servicios realizados. Si fallaba el guardado de un servicio, podía quedar una atención incompleta. Usé `transaction.atomic(using=DB)` para que un error revirtiera toda la operación.

- **Próxima semana:** Conectar las vistas con las rutas de la API y preparar una prueba que demuestre qué ocurre si falla una línea de detalle.

- **IA:** Usé ChatGPT para revisar errores y comparar mi implementación con la del manual.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
 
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

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════ 

### Nain

**Commit 4 Nain** (hash)

- **Qué hice:** Creé las rutas de la API para dueños, mascotas, servicios y atenciones (listar/crear y detalle de cada una). En `veterinaria_project/urls.py` conecté esas rutas bajo `api/` y agregué las rutas de autenticación (`csrf`, `login`, `me` y `logout`) y `api/token/`.

- **Archivos:** `veterinaria/adaptadores/urls.py` (nuevo), `veterinaria_project/urls.py`.

- **Problema y cómo lo resolví:** Agregué `api/token/` sin necesitarlo, porque el login ya maneja el token con cookie. Lo quité en el commit siguiente.

**Commit 4 de Nain (2)** (hash)

- **Qué hice:** Agregué los permisos por rol, el manejo de errores de la API y el comando para crear los roles.
  - `PermisoClinica`: veterinario tiene acceso total; recepción solo lee, crea atenciones y puede pasarlas a PAGADA.
  - `errores.py`: traduce las excepciones a respuestas 404, 409 y 400.
  - Comando `roles_huellitas`: crea los grupos veterinario y recepción y un usuario demo por cada uno.
  - Autenticación: el login ahora valida CSRF y «quién soy» devuelve los roles.
  - Configuración: `SECRET_KEY` y `DEBUG` salen de variables de entorno, `ALLOWED_HOSTS` quedó en `localhost`, el idioma pasó a `es-cl` y se conectó el manejador de errores.
  - Fijé las versiones en `requirements.txt` y quité `api/token/`.

- **Archivos:** `veterinaria/adaptadores/permisos.py`, `veterinaria/adaptadores/errores.py`, `veterinaria/management/commands/roles_huellitas.py`, `veterinaria_project/auth_views.py`, `veterinaria_project/settings.py`, `veterinaria_project/urls.py`, `requirements.txt`, `.env.example`.

- **Problema y cómo lo resolví:** `SECRET_KEY` y `DEBUG` estaban escritos directamente en `settings.py`. Los pasé a variables de entorno y agregué ambas a `.env.example`.

- **Próxima semana:** Probar la API con cada rol y corregir observaciones.

- **IA:** [se uso ia para verificar que todo este correcto]

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Joaquín

**Mi commit**
- `comit 6 villarroel` (`e413e28`) 

- **Qué hice:** Agregué los serializers de entrada y las vistas para dueños, mascotas, servicios y atenciones. Adapté las rutas con `SimpleRouter` para que cada petición llegara a la vista correspondiente. También corregí las importaciones de los repositorios y agregué una prueba de rollback de atenciones.

- **Archivos de mi commit:** `pruebas/rollback_atencion.py`, `veterinaria/adaptadores/entradas.py`, `veterinaria/adaptadores/urls.py`, `veterinaria/adaptadores/views/atenciones.py`, `veterinaria/adaptadores/views/muestras.py` y `veterinaria/infrastructure/repositories/__init__.py`.

- **Problema y cómo lo resolví:** Necesitaba demostrar que la transacción funcionaba aunque el guardado ya hubiera comenzado. Preparé una prueba que provoca un error al insertar la segunda línea de detalle y comprueba que tampoco queden guardadas la cabecera de la atención ni la primera línea.

- **Próxima semana:** Probar la API con los usuarios de veterinario y recepción y registrar en Postman qué operaciones permite cada rol.

- **IA:** Después de obtener un 40 % en la revisión de la semana 3, usé ChatGPT para comparar nuestro código con la pauta y los comentarios del profesor. Me ayudó a identificar qué ya funcionaba y qué nos faltaba en el panel de administración, los permisos y las sesiones. Con eso pudimos ordenar las correcciones del equipo. En mi parte también lo usé para aclarar dónde crear la prueba de rollback y cómo actualizar las rutas de la API.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════ 


══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Reporte del problema – Ingresos por servicio

- En la revisión identificamos que faltaba consultar cuánto ingresó por cada servicio entre dos fechas. Para completarlo, debemos crear un caso de uso que sume los subtotales de las atenciones pagadas y los agrupe por servicio. Luego habilitaremos una ruta en la API y comprobaremos los resultados en Postman. 

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════


══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

**Commit 5 de Benja**

- **Qué hice:** Programé el endpoint de reporte del problema G02, «ingresos por servicio en un rango de fechas»: `GET /api/reportes/ingresos-por-servicio/?desde=AAAA-MM-DD&hasta=AAAA-MM-DD`. El cálculo vive en el caso de uso `IngresosPorServicio`, que considera solo las atenciones PAGADAS, toma el día en hora de Chile, suma los subtotales de las líneas por servicio y devuelve su nombre con los ingresos correspondientes. La vista valida las fechas mediante un serializer y utiliza `PermisoClinica`. Además, incorporé una colección Postman en formato JSON con 41 peticiones organizadas en seis carpetas, incluyendo autenticación, operaciones CRUD, reglas de negocio, permisos por rol y reporte de ingresos, según las pruebas del Anexo B.

- **Archivos:** `veterinaria/application/use_cases/reporte_use_cases.py` (nuevo), `veterinaria/adaptadores/views/reportes.py` (nuevo), `veterinaria/adaptadores/urls.py` (modificado), `docs/Huellitas_S5.postman_collection.json` (nuevo).

- **Problemas y soluciones:** Tuve problemas con la configuración de `SECRET_KEY` de Django y la importación de la colección en la extensión de Postman para Visual Studio Code. Generé una clave secreta local y utilicé una versión del JSON con una estructura compatible con la extensión.

- **Pruebas:** Realicé pruebas de autenticación y del reporte de ingresos mediante Postman, comprobando los códigos de respuesta HTTP 200, 400 y 401.

- **Próxima semana:** Frontend React + Vite (Semana 6).

- **IA:** Utilicé Claude para revisar si había errores en el código y ChatGPT como apoyo para generar la colección JSON, configurar Postman y solucionar problemas de importación y autenticación.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Nain

**Mi commit**
- `commit 6 nain`

- **Qué hice:** Dejé lista la base de la API: revisé en `settings.py` Django REST Framework, CORS (con el origen `http://localhost:5173`), el middleware y la autenticación por token, y confirmé que las claves se leen del entorno. En el login conservé la validación CSRF y la cookie HttpOnly, y en `me` y `logout` quité la restricción exclusiva a cookie para que usen los métodos de autenticación de `settings.py`. Ajusté los permisos por rol: recepción puede agendar, cancelar y cobrar atenciones. Hice que los errores de la API respondan siempre en JSON con `mensaje` y `errores`. En las entradas agregué la validación del dígito verificador del RUT y rechacé fechas de nacimiento futuras.

- **Archivos de mi commit:** `veterinaria_project/settings.py`, `veterinaria_project/auth_views.py`, `veterinaria/adaptadores/permisos.py`, `veterinaria/adaptadores/errores.py` y `veterinaria/adaptadores/serializers/entradas.py`.

- **Problema y cómo lo resolví:** Las respuestas de error no tenían un formato único: unas llegaban como `detail` y el login devolvía otro mensaje. Unifiqué todo en `{"mensaje": ..., "errores": {...}}`, sin perder las cabeceras de autenticación de DRF. También el RUT solo se validaba por formato, así que agregué el cálculo del dígito verificador y usé el mismo formato, sin puntos, en todas las entradas.

- **Próxima semana:** Ejecutar en Postman las pruebas del Anexo B con los usuarios de veterinario y recepción, y corregir lo que falle.

- **IA:** [no use ia]


══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Semana 5 – Joaquín Villarroel

**Problema.** Al consultar una atención, faltaban los nombres de la mascota, del dueño y de los servicios. Además, los listados devolvían todos los registros en una sola respuesta.

**Cómo lo resolví.** En `serializers/salidas.py` agregué los serializers de salida para Dueño, Mascota, Servicio, Atención y Detalle de atención. Actualicé `views/maestras.py` y `views/atenciones.py` para usarlos. Ahora, al consultar una atención, se puede ver qué mascota fue atendida, quién es su dueño, qué servicios recibió y cuánto costó cada línea.

En `listados.py` agregué la búsqueda por texto, los filtros y la paginación. Por ejemplo, en el listado de mascotas se puede buscar «Luna» por nombre y filtrar por la especie `GATO`.

**Uso de IA.** Usé la IA para comparar mi código con el resultado esperado y revisar qué cambios me faltaban según la pauta de la semana 5.

**Commit asociado:** `comit 7 de villarroel`.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
**Commit 6 de Benja — Semana 6 (16/12/2026)**

- **Qué hice:** Implementé el frontend de la gestión de atenciones veterinarias utilizando React y Vite. Desarrollé el listado de atenciones, la visualización de sus detalles y un formulario para registrar nuevas atenciones con múltiples servicios, permitiendo agregar y quitar líneas, modificar cantidades y calcular automáticamente los subtotales y el total estimado. También implementé los cambios de estado según el rol del usuario y la interfaz del reporte de ingresos por servicio, conectándola con el endpoint desarrollado durante la Semana 5.

- **Archivos:** `frontend/src/Atenciones.jsx` (nuevo), `frontend/src/Nueva.jsx` (nuevo), `frontend/src/Reporte.jsx` (nuevo).

- **Problemas y soluciones:** Durante la instalación de las dependencias con pnpm se presentaron problemas por la ausencia del archivo de bloqueo y la restricción de ejecución de scripts de esbuild. Logré levantar el frontend utilizando pnpm. También identifiqué que los errores HTTP 500 durante las consultas se debían al bloqueo de la cuenta de Oracle (ORA-28000).

- **Pruebas:** Comprobé el funcionamiento del frontend, la conexión con el backend de Django, el inicio de sesión con demo_veterinario y el reconocimiento de su rol.

- **IA:** Utilicé ChatGPT para revisar la implementación de los componentes de React, resolver problemas relacionados con la instalación de dependencias mediante pnpm e identificar la causa de los errores de conexión con Oracle.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

**Actualización de Benja — Semana 6**

- **Qué hice:** Realicé pruebas funcionales del módulo de Servicios y comprobé su integración con el módulo de Atenciones. Verifiqué la creación, modificación, desactivación, eliminación, búsqueda mediante filtros y paginación de los servicios, además de las diferencias entre las opciones disponibles para los roles de veterinario y recepción.

- **Archivos revisados:** `veterinaria/domain/entities/servicio.py`, `veterinaria/domain/entities/detalle_atencion.py`, `veterinaria/application/use_cases/servicio_use_cases.py`, `veterinaria/adaptadores/serializers/entradas.py`, `frontend/src/Atenciones.jsx` y `sql/01_crear_tablas.sql`.

- **Validaciones:** Comprobé que el sistema rechaza precios negativos con una respuesta HTTP 400 y permite registrar servicios gratuitos con precio igual a cero. También comprobé que los nombres y códigos duplicados generan una respuesta HTTP 409, evitando registros repetidos.

- **Pruebas:** Registré los servicios Baño sanitario y Limpieza dental. Modifiqué el precio de Limpieza dental de $0 a $25.000, lo desactivé y comprobé que desapareciera de las opciones disponibles para nuevas atenciones. Posteriormente verifiqué que el sistema impidiera eliminar Baño sanitario por encontrarse asociado a una atención, mientras que Limpieza dental pudo eliminarse correctamente.

- **Resultados:** Las 14 comprobaciones funcionales realizadas sobre el módulo de Servicios fueron satisfactorias. Verifiqué el comportamiento de las reglas de negocio relacionadas con `PrecioServicioInvalidoError`, `ServicioDuplicadoError` y `ServicioEnUsoError`, además de la relación entre Servicio y DetalleAtencion.

- **IA:** Utilicé ChatGPT como apoyo para organizar los casos de prueba, interpretar los códigos de respuesta HTTP, revisar las validaciones implementadas en las distintas capas del proyecto y preparar la explicación técnica de mis funcionalidades para la defensa.


══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

**Commit 6 de Naín — Semana 6 **

- **Qué hice:** Armé la base del frontend en React con Vite y todo lo que une la aplicación con Django. Implementé el inicio de sesión con cookie HttpOnly y CSRF, la recuperación de la sesión al recargar y el cierre de sesión. Controlé las rutas con `#/`, de modo que las pantallas privadas redirigen al login si no hay sesión. El menú y las acciones visibles dependen del rol del usuario (veterinario o recepción). Centralicé las peticiones al backend en un solo módulo, que maneja cookies, CSRF y los errores de la API, y creé los avisos compartidos de carga, éxito y error, junto con el formato de dinero chileno. También definí los estilos generales de las pantallas.

- **Archivos:** `frontend/package.json` (nuevo), `frontend/package-lock.json` (nuevo, generado por npm), `frontend/index.html` (nuevo), `frontend/.env.example` (nuevo), `frontend/.gitignore` (nuevo), `frontend/src/api.js` (nuevo), `frontend/src/comun.jsx` (nuevo), `frontend/src/main.jsx` (nuevo), `frontend/src/estilos.css` (nuevo).

- **Problemas y soluciones:** Como el token viaja en una cookie HttpOnly, JavaScript no puede leerlo. Para saber si había sesión, la aplicación consulta `auth/me/` al cargar y muestra «Recuperando sesión...» mientras responde. Cuando cualquier petición devuelve 401, `api.js` avisa y se vuelve al login. Para evitar rechazos de Django, cada petición que escribe pide primero el token CSRF y lo envía en `X-CSRFToken`. Fijé el puerto 5173 con `strictPort`, para que coincida con CORS y CSRF del backend.

- **Pruebas:**. Por ejemplo: abrir `#/reporte` sin sesión, entrar con `demo_veterinario`, recargar con F5 y ver que sigue la sesión, salir y comprobar que las rutas privadas se bloquean, entrar con `demo_recepcion` y ver que se ocultan las acciones de veterinario, y ejecutar `npm run build`.

- **IA:** [no se uso]

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════

### Semana 6 – Joaquín Villarroel

**Mi commit**
- `comit 8 de villarroel`

**Qué hice**
- Desarrollé las pantallas de administración de dueños, mascotas y servicios utilizando React y Vite.
- Implementé formularios para crear, editar y eliminar registros con confirmación.
- Agregué búsqueda, filtros y paginación en los listados.
- Conecté los formularios con la API del backend y configuré la visualización de botones según el rol del usuario.
- Incorporé mensajes de error, confirmación y carga.

**Archivos modificados y creados**
- `frontend/src/campos.js`
- `frontend/src/Lista.jsx`
- `frontend/src/Maestras.jsx`

**Problema y cómo lo resolví**
- Cada entidad tenía diferentes campos y necesitaba realizar operaciones similares. Para evitar repetir código, creé componentes reutilizables y configuré los campos correspondientes a cada entidad en `campos.js`.
- También tuve que adaptar los listados al formato de respuesta de la API, utilizando `results` para mostrar los registros y `next` y `previous` para controlar la paginación.

**Uso de IA**
- Utilicé la IA para revisar errores, comparar mi código con el resultado esperado y entender cómo conectar los componentes de React con la API de Django. Adapté los formularios, filtros y listados según las necesidades de nuestro proyecto.


### Actualización Semana 6 – Joaquín Villarroel

**Mi commit**
- `comit 9 de villarroel`

**Qué hice**
- Actualicé el README principal según las observaciones del profesor.
- Agregué las instrucciones de instalación y ejecución del frontend.
- Documenté los usuarios de prueba y sus respectivos permisos.
- Incorporé la explicación del reporte de ingresos por servicio, incluyendo su funcionamiento y un ejemplo de resultado.
- Creé el README del frontend.
- Generé el archivo package-lock.json mediante npm install.

**Archivos modificados y creados**
- `README.md`
- `frontend/README.md`
- `frontend/package-lock.json`

**Problema y cómo lo resolví**
- Después de revisar la retroalimentación del profesor, identifiqué que faltaba documentación sobre el frontend y el reporte de ingresos por servicio. También faltaba el archivo package-lock.json en el repositorio. Para solucionarlo, completé la documentación pendiente y generé automáticamente el archivo de dependencias mediante npm install.

**Uso de IA**
- Utilicé la IA para interpretar las observaciones del profesor, revisar qué documentación faltaba y entender cómo generar correctamente el archivo package-lock.json. Adapté las recomendaciones a la estructura de nuestro proyecto.

══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════