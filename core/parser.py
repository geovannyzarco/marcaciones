import csv


def leer_archivo_marcaciones(file_path):
    data = []
    with open(file_path, newline='', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter='\t')

        for row in reader:
            row = [campo.strip() for campo in row if campo.strip()]
            if len(row) < 6:
                continue
            data.append(row[:6])

    return data
