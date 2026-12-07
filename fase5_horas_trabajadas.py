# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Registro de horas trabajadas y clasificación de la jornada laboral

Estudiante: María Camila Barrios Borrero
Programa: Ingeniería Electrónica

Descripción:
    Una matriz registra las horas trabajadas por un equipo durante la semana
    con el formato [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes].
    El programa calcula el total de horas semanales de cada recurso y clasifica
    su jornada como "Sobretiempo" (más de 40 horas) u "Horario estándar".
"""

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
UMBRAL_HORAS_SEMANALES = 40          # Límite de horas para una jornada estándar
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
CLASIFICACION_SOBRETIEMPO = "Sobretiempo"
CLASIFICACION_ESTANDAR = "Horario estándar"

# ---------------------------------------------------------------------------
# Datos iniciales: matriz de 4 recursos x (nombre + 5 días)
# Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------------------
registro_horas = [
    ["Ana Gómez",      8,   8,   8,   8,   8],    # 40.0 h -> caso límite
    ["Carlos Rojas",   9,  10, 8.5,   9,   9],    # 45.5 h
    ["Laura Pérez",    7,   6,   8,   7,   5],    # 33.0 h
    ["Jorge Medina",  10,   9,   9,   8,   7],    # 43.0 h
]


# ---------------------------------------------------------------------------
# Funciones (módulos)
# ---------------------------------------------------------------------------
def calcular_total_horas(fila):
    """Suma las horas de lunes a viernes de un recurso usando un ciclo for.

    La posición 0 de la fila es el nombre, por eso el recorrido inicia en 1.
    """
    total = 0
    for indice in range(1, len(fila)):
        total = total + fila[indice]
    return total


def clasificar_jornada(total_horas):
    """Devuelve la clasificación de la jornada según el umbral de 40 horas."""
    if total_horas > UMBRAL_HORAS_SEMANALES:
        return CLASIFICACION_SOBRETIEMPO
    else:
        return CLASIFICACION_ESTANDAR


def evaluar_recurso(fila):
    """Función principal del problema: calcula el total semanal de un recurso
    y clasifica su jornada. Retorna una tupla (nombre, total, clasificación)."""
    nombre = fila[0]
    total = calcular_total_horas(fila)
    clasificacion = clasificar_jornada(total)
    return nombre, total, clasificacion


def validar_matriz(matriz):
    """Verifica que cada fila tenga nombre + 5 valores numéricos entre 0 y 24.

    Retorna True si la matriz es válida; en caso contrario, informa el error.
    """
    es_valida = True
    for fila in matriz:
        if len(fila) != len(DIAS_SEMANA) + 1:
            print(f"Error: la fila de '{fila[0]}' no tiene los 5 días registrados.")
            es_valida = False
            continue
        for posicion in range(1, len(fila)):
            horas = fila[posicion]
            if not isinstance(horas, (int, float)) or horas < 0 or horas > 24:
                dia = DIAS_SEMANA[posicion - 1]
                print(f"Error: valor no válido ({horas}) para {fila[0]} el día {dia}.")
                es_valida = False
    return es_valida


def mostrar_registro(matriz):
    """Imprime la matriz de horas diarias en forma de tabla."""
    print("\nREGISTRO DE HORAS DIARIAS")
    encabezado = f"{'Recurso':<16}"
    for dia in DIAS_SEMANA:
        encabezado += f"{dia[:3]:>7}"
    print(encabezado)
    print("-" * len(encabezado))
    for fila in matriz:
        linea = f"{fila[0]:<16}"
        for posicion in range(1, len(fila)):
            linea += f"{fila[posicion]:>7.1f}"
        print(linea)


def mostrar_informe(matriz):
    """Recorre la matriz, evalúa cada recurso e imprime el informe final."""
    print("\nINFORME SEMANAL DE JORNADA LABORAL")
    print(f"{'Recurso':<16}{'Total horas':>12}   {'Clasificación'}")
    print("-" * 48)

    contador_sobretiempo = 0
    for fila in matriz:
        nombre, total, clasificacion = evaluar_recurso(fila)
        print(f"{nombre:<16}{total:>12.1f}   {clasificacion}")
        if clasificacion == CLASIFICACION_SOBRETIEMPO:
            contador_sobretiempo += 1

    print("-" * 48)
    print(f"Umbral de jornada estándar: {UMBRAL_HORAS_SEMANALES} horas semanales")
    print(f"Recursos en sobretiempo: {contador_sobretiempo} de {len(matriz)}")


def main():
    """Punto de entrada del programa."""
    print("=" * 48)
    print("  CONTROL DE HORAS TRABAJADAS - FASE 5 POA")
    print("=" * 48)
    if validar_matriz(registro_horas):
        mostrar_registro(registro_horas)
        mostrar_informe(registro_horas)
    else:
        print("Corrija los datos de la matriz antes de generar el informe.")


if __name__ == "__main__":
    main()
