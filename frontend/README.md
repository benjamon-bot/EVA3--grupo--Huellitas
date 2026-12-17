# Huellitas – Frontend

Aplicación web desarrollada con React y Vite, conectada a una API
REST desarrollada con Django REST Framework.

## Requisitos

- Node.js 22 o 24.
- npm.
- Backend Django funcionando.
- Base de datos Oracle configurada.

## Instalación

Abrir una terminal en la raíz del proyecto y ejecutar:

```powershell
cd frontend
if (!(Test-Path .env)) { Copy-Item .env.example .env }
npm ci
npm run dev
```

## Configuración

El archivo .env debe contener la siguiente variable:

```env
VITE_API_URL=http://localhost:8000/api
```

## Ejecución del backend

Desde la raíz del proyecto, con el entorno virtual activo:

```powershell
python manage.py check
python manage.py migrate
python manage.py roles_huellitas
python manage.py runserver
```

## Acceso al sistema

Abrir http://localhost:5173

| Usuario | Rol |
|---------|-----|
| demo_veterinario | Veterinario |
| demo_recepcion | Recepción |

Las contraseñas se configuran localmente al crear los usuarios.

## Funcionalidades

- Inicio y cierre de sesión.
- Recuperación de sesión.
- Gestión de dueños, mascotas y servicios.
- Búsqueda, filtros y paginación.
- Registro de atenciones con múltiples servicios.
- Cambio de estados de las atenciones.
- Reporte de ingresos por servicio.
- Control de permisos según el rol.
- Visualización de errores de la API.

## Seguridad

La autenticación utiliza cookies HttpOnly y protección CSRF.

## Pruebas de funcionamiento

1. Iniciar sesión como veterinario.
2. Crear un dueño y una mascota.
3. Registrar dos servicios.
4. Agendar una atención con ambos servicios.
5. Cambiar su estado a REALIZADA.
6. Iniciar sesión como recepción.
7. Cobrar la atención.
8. Consultar el reporte de ingresos.
9. Comprobar que los montos coincidan.
10. Cerrar sesión.

## Compilación

```powershell
npm run build
```