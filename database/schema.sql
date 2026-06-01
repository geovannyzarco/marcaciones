CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT UNIQUE,
    nombre TEXT,
    id_huella_1 TEXT,
    id_huella_2 TEXT,
    estado TEXT,
    horario_id INTEGER,
    FOREIGN KEY (horario_id) REFERENCES horarios(id)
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
    fecha TEXT,
    hora TEXT,
    fecha_hora TEXT,
    fuente TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_marcaciones_unico ON marcaciones(codigo_empleado, fecha_hora, fuente);
CREATE INDEX IF NOT EXISTS idx_marcaciones_codigo ON marcaciones(codigo_empleado);
