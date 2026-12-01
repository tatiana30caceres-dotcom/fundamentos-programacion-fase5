# ==============================================================================
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# ==============================================================================

def calcular_compromiso(duracion_segundos, num_clics):
    """
    Calcula la clasificación de compromiso de una sesión según su duración y clics.
    
    Parámetros:
        duracion_segundos (int/float): Duración de la sesión en segundos.
        num_clics (int): Cantidad de clics realizados en la sesión.
        
    Retorna:
        str: Clasificación del compromiso ("Alto", "Bajo" o "Medio").
    """
    if duracion_segundos > 180 and num_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones e imprime el informe final de compromiso.
    
    Parámetros:
        matriz_sesiones (list): Lista de listas con formato [ID, Duración, Clics].
    """
    print("=" * 48)
    print("   INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 48)
    print(f"{'ID del Cliente':<20} | {'Nivel de Compromiso':<20}")
    print("-" * 48)

    # Estructura repetitiva para recorrer cada fila (sesión) de la matriz
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamado a la función modular de lógica de negocio
        clasificacion = calcular_compromiso(duracion, clics)

        print(f"{id_cliente:<20} | {clasificacion:<20}")

    print("=" * 48)


def main():
    # Matriz con 6 sesiones (cumple el requisito de al menos 5 sesiones)
    # Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Cumple Alto: >180s y >8 clics
        ["CLI-102", 45, 5],    # Cumple Bajo: <60s
        ["CLI-103", 120, 6],   # Cumple Medio: ni Alto ni Bajo
        ["CLI-104", 300, 2],   # Cumple Bajo: <3 clics (prevalece condición or)
        ["CLI-105", 180, 9],   # Cumple Medio: duración es 180 (no es >180)
        ["CLI-106", 195, 10]   # Cumple Alto: >180s y >8 clics
    ]

    # Ejecución del procedimiento de reporte
    generar_informe(sesiones_clientes)


# Punto de entrada del programa
if __name__ == "__main__":
    main()