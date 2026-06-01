import csv

DELIMITADORES = {
    "AUTO": None,
    "COMA": ",",
    "PUNTO_COMA": ";",
    "TAB": "\t"
}


def detectar_delimitador(linea):
    candidatos = [",", ";", "\t"]

    conteos = {d: linea.count(d) for d in candidatos}

    return max(conteos, key=conteos.get)


def leer_marcaciones(file_path, tipo_delimitador="AUTO"):

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        lineas = [l.strip() for l in f if l.strip()]

    if not lineas:
        return []

    delimiter = DELIMITADORES[tipo_delimitador]

    if delimiter is None:
        delimiter = detectar_delimitador(lineas[0])

    reader = csv.reader(lineas, delimiter=delimiter)

    return list(reader)