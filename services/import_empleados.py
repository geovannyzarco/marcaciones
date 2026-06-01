import csv
from database.db import get_connection

def importar_empleados(file_path):
    conn = get_connection()
    cursor = conn.cursor()
    
    with open(file_path, newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader,None)  # Saltar la fila de encabezado
        
        for row in reader:
            if len(row) < 6:
                continue
            cursor.execute("""
                        INSERT OR IGNORE INTO empleados (codigo, nombre, id_huella_1, id_huella_2, estado) VALUES (?, ?, ?, ?, ?)""", row[1:6])
    conn.commit()
    conn.close()  