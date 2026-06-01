import csv
from database.db import get_connection

def importar_horarios(file_path):
    conn = get_connection()
    cursor = conn.cursor()

    with open(file_path, newline='', encoding='utf-8') as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) < 4:
                continue
            cursor.execute("""
                INSERT INTO horarios (horario, entrada, salida)
                VALUES (?, ?, ?)
            """, row[1:4])

    conn.commit()
    conn.close()