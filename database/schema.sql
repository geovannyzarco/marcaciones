CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT UNIQUE,
    nombre TEXT,
    id_huella_1 TEXT unique,
    id_huella_2 TEXT unique,
    estado TEXT
);

CREATE TABLE IF NOT EXISTS horarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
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

CREATE INDEX IF NOT EXISTS idx_empleados_codigo ON empleados(codigo);
CREATE INDEX IF NOT EXISTS idx_marcaciones_codigo ON marcaciones(codigo_empleado);