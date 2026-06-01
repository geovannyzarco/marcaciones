from database.db import init_db
from services.import_empleados import importar_empleados
from services.import_horarios import importar_horarios

def main():
    print("Inicializando sistema...")
    init_db()

    print("Cargando empleados...")
    importar_empleados("data/empleados.csv")

    print("Cargando horarios...")
    importar_horarios("data/horarios.csv")

    print("Sistema listo.")

if __name__ == "__main__":
    main()

from core.parser import leer_archivo_marcaciones

def main():
    data = leer_archivo_marcaciones("data/marcaciones.txt")

    print("=== PREVIEW MARCACIONES ===")

    for i, row in enumerate(data[:10]):
        print(i, row)

if __name__ == "__main__":
    main()