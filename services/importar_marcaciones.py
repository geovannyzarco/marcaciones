from database.db import get_connection


def _parse_fecha_hora(fecha_hora_raw):
    if not fecha_hora_raw:
        return None, None

    texto = fecha_hora_raw.strip().replace('T', ' ').replace('/', '-')
    partes = texto.split()
    if len(partes) < 2:
        return None, None

    return partes[0], partes[1]


def importar_marcaciones(datos, columna_codigo, columna_fecha, fuente='DESCONOCIDO'):
    if columna_codigo == columna_fecha:
        raise ValueError('Las columnas de código y fecha/hora no pueden ser iguales.')

    conn = get_connection()
    cursor = conn.cursor()
    registros_importados = 0

    for fila in datos:
        if len(fila) <= max(columna_codigo, columna_fecha):
            continue

        codigo = fila[columna_codigo].strip()
        fecha_hora = fila[columna_fecha].strip()

        if not codigo or not fecha_hora:
            continue

        fecha, hora = _parse_fecha_hora(fecha_hora)
        if not fecha or not hora:
            continue

        cursor.execute(
            """
            INSERT OR IGNORE INTO marcaciones
            (codigo_empleado, fecha, hora, fecha_hora, fuente)
            VALUES (?, ?, ?, ?, ?)
            """,
            (codigo, fecha, hora, fecha_hora, fuente)
        )

        registros_importados += cursor.rowcount

    conn.commit()
    conn.close()
    return registros_importados
