CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero TEXT,
    codigo TEXT,
    nombre TEXT,
    id_huella_1 TEXT,
    id_huella_2 TEXT,
    estado TEXT
);

CREATE TABLE IF NOT EXISTS horarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero TEXT,
    horario TEXT,
    entrada TEXT,
    salida TEXT
);

CREATE TABLE IF NOT EXISTS marcaciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_empleado TEXT,
    fecha_hora TEXT,
    fuente TEXT
);