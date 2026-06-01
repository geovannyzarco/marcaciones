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