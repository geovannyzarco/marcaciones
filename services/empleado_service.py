import sqlite3
from database.db import get_connection


def obtener_empleados():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, codigo, nombre, id_huella_1, id_huella_2, estado FROM empleados ORDER BY codigo"
    )
    empleados = cursor.fetchall()
    conn.close()
    return empleados


def crear_empleado(codigo, nombre, id_huella_1=None, id_huella_2=None, estado='ACTIVO'):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO empleados (codigo, nombre, id_huella_1, id_huella_2, estado) VALUES (?, ?, ?, ?, ?)",
            (codigo, nombre, id_huella_1, id_huella_2, estado)
        )
        conn.commit()
        empleado_id = cursor.lastrowid
    finally:
        conn.close()
    return empleado_id


def actualizar_empleado(empleado_id, codigo, nombre, id_huella_1=None, id_huella_2=None, estado='ACTIVO'):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE empleados SET codigo = ?, nombre = ?, id_huella_1 = ?, id_huella_2 = ?, estado = ? WHERE id = ?",
            (codigo, nombre, id_huella_1, id_huella_2, estado, empleado_id)
        )
        conn.commit()
    finally:
        conn.close()
    return cursor.rowcount
