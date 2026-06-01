from datetime import datetime

def analizar_asistencia(marcaciones, entrada_horario, salida_horario):
    """
    marcaciones = lista de datetime
    """

    if not marcaciones:
        return None

    primera = min(marcaciones)
    ultima = max(marcaciones)

    entrada_horario = datetime.strptime(entrada_horario, "%H:%M")
    salida_horario = datetime.strptime(salida_horario, "%H:%M")

    estado_entrada = "OK" if primera.time() <= entrada_horario.time() else "TARDE"
    estado_salida = "OK" if ultima.time() >= salida_horario.time() else "TEMPRANO"

    return {
        "entrada_real": primera,
        "salida_real": ultima,
        "estado_entrada": estado_entrada,
        "estado_salida": estado_salida
    }