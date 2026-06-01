import sqlite3

DB_PATH = 'marcaciones.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

# Alias compatible con los servicios existentes
get_connection = get_db_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    with open('database/schema.sql', 'r', encoding='utf-8') as f:
        cursor.executescript(f.read())

    conn.commit()
    _migrate_marcaciones_table(conn)
    _create_marcaciones_fecha_index(conn)
    conn.commit()
    conn.close()


def _create_marcaciones_fecha_index(conn):
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(marcaciones)")
    columnas = [fila[1] for fila in cursor.fetchall()]
    if 'fecha' in columnas:
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_marcaciones_fecha ON marcaciones(fecha)")


def _parse_fecha_hora(fecha_hora_raw):
    if not fecha_hora_raw:
        return None, None

    texto = fecha_hora_raw.strip().replace('T', ' ').replace('/', '-')
    partes = texto.split()
    if len(partes) < 2:
        return None, None

    return partes[0], partes[1]


def _migrate_marcaciones_table(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='marcaciones'")
    if not cursor.fetchone():
        return

    cursor.execute("PRAGMA table_info(marcaciones)")
    columnas = [fila[1] for fila in cursor.fetchall()]

    agregar_fecha = 'fecha' not in columnas
    agregar_hora = 'hora' not in columnas

    if agregar_fecha:
        cursor.execute("ALTER TABLE marcaciones ADD COLUMN fecha TEXT")
    if agregar_hora:
        cursor.execute("ALTER TABLE marcaciones ADD COLUMN hora TEXT")

    if agregar_fecha or agregar_hora:
        cursor.execute("SELECT id, fecha_hora FROM marcaciones")
        for registro_id, fecha_hora in cursor.fetchall():
            if fecha_hora:
                fecha, hora = _parse_fecha_hora(fecha_hora)
                if fecha and hora:
                    cursor.execute(
                        "UPDATE marcaciones SET fecha = ?, hora = ? WHERE id = ?",
                        (fecha, hora, registro_id)
                    )
