-- ============================================================
-- G02 - CLINICA VETERINARIA HUELLITAS
-- Script 02: datos de ejemplo
-- ============================================================


-- ============================================================
-- DUENOS
-- ============================================================

INSERT INTO duenos (
    rut,
    nombre,
    telefono,
    email,
    direccion
)
VALUES (
    '12345678-5',
    'Ana Rojas Soto',
    '+56911111111',
    'ana.rojas@correo.cl',
    'Av. Brasil 123, Santiago'
);


INSERT INTO duenos (
    rut,
    nombre,
    telefono,
    email,
    direccion
)
VALUES (
    '15872340-9',
    'Benjamin Munoz Diaz',
    '+56922222222',
    'benjamin.munoz@correo.cl',
    'Los Carrera 456, Concepcion'
);


INSERT INTO duenos (
    rut,
    nombre,
    telefono,
    email,
    direccion
)
VALUES (
    '17403921-6',
    'Camila Perez Lagos',
    '+56933333333',
    'camila.perez@correo.cl',
    'Av. Central 789, Santiago'
);


-- ============================================================
-- MASCOTAS
-- ============================================================

INSERT INTO mascotas (
    rut_dueno,
    nombre,
    especie,
    raza,
    fecha_nacimiento,
    sexo,
    activo
)
VALUES (
    '12345678-5',
    'Luna',
    'PERRO',
    'Labrador',
    DATE '2021-04-15',
    'HEMBRA',
    1
);


INSERT INTO mascotas (
    rut_dueno,
    nombre,
    especie,
    raza,
    fecha_nacimiento,
    sexo,
    activo
)
VALUES (
    '15872340-9',
    'Milo',
    'GATO',
    'Siames',
    DATE '2022-08-10',
    'MACHO',
    1
);


INSERT INTO mascotas (
    rut_dueno,
    nombre,
    especie,
    raza,
    fecha_nacimiento,
    sexo,
    activo
)
VALUES (
    '17403921-6',
    'Copito',
    'CONEJO',
    NULL,
    DATE '2023-01-20',
    'MACHO',
    1
);


-- ============================================================
-- SERVICIOS
-- ============================================================

INSERT INTO servicios (
    codigo, nombre,
    descripcion,
    precio,
    activo
)
VALUES (
    'S001', 'Consulta general',
    'Evaluacion general realizada por la clinica veterinaria',
    20000,
    1
);


INSERT INTO servicios (
    codigo, nombre,
    descripcion,
    precio,
    activo
)
VALUES (
    'S002', 'Vacunacion',
    'Aplicacion de vacuna indicada para la mascota',
    15000,
    1
);


INSERT INTO servicios (
    codigo, nombre,
    descripcion,
    precio,
    activo
)
VALUES (
    'S003', 'Desparasitacion',
    'Tratamiento de desparasitacion interna o externa',
    12000,
    1
);


INSERT INTO servicios (
    codigo, nombre,
    descripcion,
    precio,
    activo
)
VALUES (
    'S004', 'Corte de unas',
    'Corte y revision de las unas de la mascota',
    8000,
    1
);


-- ============================================================
-- ATENCION DE EJEMPLO PARA LUNA
-- Se registra una atencion realizada por un total de 35000.
-- ============================================================

INSERT INTO atenciones (
    id_mascota,
    motivo,
    diagnostico,
    total,
    estado
)
SELECT
    id_mascota,
    'Control general y vacunacion',
    'Mascota en buenas condiciones generales',
    35000,
    'REALIZADA'
FROM mascotas
WHERE nombre = 'Luna'
AND rut_dueno = '12345678-5';


-- ============================================================
-- DETALLE 1: CONSULTA GENERAL
-- ============================================================

INSERT INTO detalle_atencion (
    id_atencion,
    id_servicio,
    cantidad,
    precio_unitario
)
SELECT
    a.id_atencion,
    s.id_servicio,
    1,
    s.precio
FROM atenciones a
INNER JOIN mascotas m
    ON m.id_mascota = a.id_mascota
CROSS JOIN servicios s
WHERE m.nombre = 'Luna'
AND m.rut_dueno = '12345678-5'
AND s.nombre = 'Consulta general';


-- ============================================================
-- DETALLE 2: VACUNACION
-- ============================================================

INSERT INTO detalle_atencion (
    id_atencion,
    id_servicio,
    cantidad,
    precio_unitario
)
SELECT
    a.id_atencion,
    s.id_servicio,
    1,
    s.precio
FROM atenciones a
INNER JOIN mascotas m
    ON m.id_mascota = a.id_mascota
CROSS JOIN servicios s
WHERE m.nombre = 'Luna'
AND m.rut_dueno = '12345678-5'
AND s.nombre = 'Vacunacion';


-- Confirma todos los cambios.

INSERT INTO duenos (rut, nombre, telefono, email, direccion)
VALUES ('18654207-K', 'Paula Fuentes Araya', '+56944556677', 'paula.fuentes@correo.cl', 'Pasaje Los Aromos 210, Renca');

INSERT INTO duenos (rut, nombre, telefono, email, direccion)
VALUES ('14290385-7', 'Luis Rojas Vera', '+56955667788', 'luis.rojas@correo.cl', 'Av. Condell 845, Providencia');

INSERT INTO mascotas (rut_dueno, nombre, especie, raza, fecha_nacimiento, sexo)
VALUES ('18654207-K', 'Nube', 'GATO', 'Angora', DATE '2020-06-12', 'HEMBRA');

INSERT INTO mascotas (rut_dueno, nombre, especie, raza, fecha_nacimiento, sexo)
VALUES ('14290385-7', 'Sol', 'PERRO', 'Quiltro', DATE '2019-11-03', 'MACHO');

INSERT INTO servicios (codigo, nombre, descripcion, precio, activo)
VALUES ('S005', 'Control dental', 'Revision y limpieza dental de la mascota', 16000, 1);

-- AGENDADA (Milo)
INSERT INTO atenciones (id_mascota, fecha, motivo, total, estado)
SELECT id_mascota, TIMESTAMP '2026-12-10 13:00:00', 'Control de rutina', 20000, 'AGENDADA'
FROM mascotas WHERE nombre = 'Milo';

INSERT INTO detalle_atencion (id_atencion, id_servicio, cantidad, precio_unitario)
SELECT a.id_atencion, s.id_servicio, 1, s.precio
FROM atenciones a CROSS JOIN servicios s
WHERE a.motivo = 'Control de rutina' AND s.nombre = 'Consulta general';

-- REALIZADA (Copito)
INSERT INTO atenciones (id_mascota, fecha, motivo, diagnostico, total, estado)
SELECT id_mascota, TIMESTAMP '2026-11-20 14:30:00', 'Desparasitacion preventiva', 'Sin hallazgos', 12000, 'REALIZADA'
FROM mascotas WHERE nombre = 'Copito';

INSERT INTO detalle_atencion (id_atencion, id_servicio, cantidad, precio_unitario)
SELECT a.id_atencion, s.id_servicio, 1, s.precio
FROM atenciones a CROSS JOIN servicios s
WHERE a.motivo = 'Desparasitacion preventiva' AND s.nombre = 'Desparasitacion';

-- PAGADA (Nube): vacuna 15000 + corte de unas 8000 = 23000
INSERT INTO atenciones (id_mascota, fecha, motivo, diagnostico, total, estado)
SELECT id_mascota, TIMESTAMP '2026-11-05 15:00:00', 'Vacuna anual y corte de unas', 'Control al dia', 23000, 'PAGADA'
FROM mascotas WHERE nombre = 'Nube';

INSERT INTO detalle_atencion (id_atencion, id_servicio, cantidad, precio_unitario)
SELECT a.id_atencion, s.id_servicio, 1, s.precio
FROM atenciones a CROSS JOIN servicios s
WHERE a.motivo = 'Vacuna anual y corte de unas' AND s.nombre IN ('Vacunacion', 'Corte de unas');

-- CANCELADA (Sol)
INSERT INTO atenciones (id_mascota, fecha, motivo, total, estado)
SELECT id_mascota, TIMESTAMP '2026-11-28 12:00:00', 'Consulta cancelada por el dueno', 20000, 'CANCELADA'
FROM mascotas WHERE nombre = 'Sol';

INSERT INTO detalle_atencion (id_atencion, id_servicio, cantidad, precio_unitario)
SELECT a.id_atencion, s.id_servicio, 1, s.precio
FROM atenciones a CROSS JOIN servicios s
WHERE a.motivo = 'Consulta cancelada por el dueno' AND s.nombre = 'Consulta general';



COMMIT;
