import csv
import os

DELIMITADORES = [",", ";", "\t"]


def detectar_delimitador(linea):
    conteos = {d: linea.count(d) for d in DELIMITADORES}
    return max(conteos, key=conteos.get)


def detectar_archivo(file_path):
    """
    Detecta extensión solo como referencia, NO como regla
    """
    return os.path.splitext(file_path)[1].lower()


def leer_marcaciones(file_path, delimiter=None):
    """
    Lee cualquier archivo de marcaciones (.txt, .csv, .dat)
    """

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        lineas = [l.strip() for l in f if l.strip()]

    if not lineas:
        return []

    # detectar delimitador automáticamente si no se define
    if delimiter is None:
        delimiter = detectar_delimitador(lineas[0])

    if delimiter == "TAB":
        delimiter = "\t"

    reader = csv.reader(lineas, delimiter=delimiter)

    data = [row for row in reader if len(row) > 0]

    return data