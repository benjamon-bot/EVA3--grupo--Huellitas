# Huellitas – Clínica veterinaria (G02)

## 1. Requisitos

- Python 3.12 o superior.
- Git.
- Cuenta en Oracle FreeSQL.
- Node.js 22 o 24 y npm.

## 2. Instalación del backend

### Paso 1. Clonar el repositorio

```powershell
git clone https://github.com/benjamon-bot/EVA3--grupo--Huellitas.git
cd EVA3--grupo--Huellitas
```

### Paso 2. Crear el entorno virtual e instalar dependencias

```powershell
python -m venv entorno
./entorno/Scripts/Activate.ps1
pip install -r requirements.txt
```

### Paso 3. Configurar las variables de entorno

```powershell
Copy-Item .env.example .env
```

Completar `DB_HOST`, `DB_PORT`, `SECRET_KEY`, `DB_SERVICE`, `DB_USER` y `DB_PASSWORD` con los datos propios.

Para desarrollo local utilizar `DEBUG=true`.

El archivo `.env` contiene credenciales privadas y no debe subirse al repositorio.

### Paso 4. Crear la base de datos en Oracle

Ejecutar los siguientes scripts en SQL Developer o FreeSQL, respetando el orden.

1. `sql/01_crear_tablas.sql`
2. `sql/02_datos_ejemplo.sql`

El primer script elimina las tablas anteriores y crea las nuevas. El segundo inserta los datos de ejemplo.

### Paso 5. Configurar Django

```powershell
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py roles_huellitas
```

Las migraciones crean las tablas internas de Django en SQLite. El comando `roles_huellitas` crea los grupos y usuarios de prueba.

### Paso 6. Ejecutar el backend

```powershell
python manage.py runserver
```

- Administración: http://localhost:8000/admin/
- API: http://localhost:8000/api/

## 3. Instalación del frontend

Con Django funcionando, abrir otra terminal en la raíz del proyecto.

```powershell
cd frontend
Copy-Item .env.example .env
npm ci
npm run dev
```

El archivo `frontend/.env` debe contener:

```env
VITE_API_URL=http://localhost:8000/api
```

Abrir http://localhost:5173 en el navegador.

Utilizar localhost en ambos servidores para el correcto funcionamiento de las cookies y CORS.

Consultar también el [README del frontend](frontend/README.md).

## 4. Usuarios de prueba

| Usuario | Rol | Permisos |
|---|---|---|
| demo_veterinario | veterinario | Administración completa del sistema |
| demo_recepcion | recepcion | Consultar información, crear y editar dueños y mascotas, agendar, cancelar y cobrar atenciones |

El usuario de recepción no puede eliminar registros, modificar servicios o precios ni marcar atenciones como realizadas.

Las contraseñas se configuran localmente mediante el comando `python manage.py roles_huellitas`.

Ambos usuarios pueden iniciar sesión desde el frontend.

## 5. Reglas de negocio

### R1 – Atenciones duplicadas

Una mascota no puede tener dos atenciones en estado AGENDADA durante el mismo día.

### R2 – Servicios activos y cálculo del total

Solo se pueden agregar servicios activos a una atención. El total se calcula automáticamente sumando los subtotales de sus detalles.

- Subtotal = cantidad × precio unitario.
- Total = suma de los subtotales.

### R3 – Eliminación protegida

No se puede eliminar un dueño que tenga mascotas registradas ni una mascota que tenga atenciones asociadas.

### Estados de las atenciones

Las transiciones permitidas son:

- AGENDADA → REALIZADA → PAGADA.
- AGENDADA → CANCELADA.

Solo se pueden eliminar atenciones en estado AGENDADA.

## 6. Reporte de ingresos por servicio

El sistema permite consultar los ingresos generados por cada servicio veterinario dentro de un rango de fechas.

El caso de uso `IngresosPorServicio` considera únicamente las atenciones en estado PAGADA, agrupa los detalles por servicio y suma sus subtotales.

El cálculo utiliza la fecha de atención en la zona horaria de Chile e incluye ambas fechas seleccionadas.

### Consulta desde la API

```http
GET /api/reportes/ingresos-por-servicio/?desde=2026-12-01&hasta=2026-12-31
```

### Consulta desde el frontend

1. Iniciar sesión.
2. Ingresar a la sección Ingresos.
3. Seleccionar la fecha de inicio y término.
4. Presionar Consultar.

### Ejemplo de resultado

| Servicio | Ingresos |
|---|---:|
| Consulta | $15.000 |
| Vacuna | $40.000 |
| Total | $55.000 |

## 7. Colección de Postman

La colección con las pruebas de autenticación, operaciones CRUD, permisos, reglas de negocio y reporte se encuentra en:

`docs/Huellitas_S5_VSCode.postman_collection.json`

Para utilizarla, importar el archivo en Postman con el servidor Django en ejecución y configurar las credenciales locales.