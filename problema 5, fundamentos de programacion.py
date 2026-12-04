# -----------------------------------------------------------
# Nombre del estudiante: pedro santamaria
# Grupo: B_2204
# Programa: ingenieria electronica
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 5
# Código Fuente: autoría propia
# -----------------------------------------------------------

# Constante de negocio: umbral de horas semanales (en horas)
LIMITE_HORAS_SEMANALES = 40

# Matriz de datos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Carlos Ramírez", 8, 9, 8, 9, 8],
    ["Laura Gómez", 8, 8, 8, 8, 8],
    ["Andrés Torres", 7, 8, 6, 8, 7],
    ["Marcela Díaz", 10, 9, 10, 8, 9],
]


def calcular_jornada(horas_diarias):
    """Recibe la lista de horas de un recurso (Lunes a Viernes) y retorna
    una tupla con (total de horas semanales, clasificación de la jornada)."""
    total_semanal = 0

    # Estructura de repetición: acumula las horas de cada día
    for horas in horas_diarias:
        total_semanal += horas

    # Estructura de control: clasifica la jornada según el umbral
    if total_semanal > LIMITE_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_semanal, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de horas por recurso."""
    print("=" * 62)
    print("      INFORME DE HORAS SEMANALES DEL EQUIPO DE TRABAJO")
    print("=" * 62)
    print(f"{'Recurso':<20}{'Total horas':>12}   {'Clasificación':<18}")
    print("-" * 62)

    cantidad_sobretiempo = 0

    # Estructura de repetición: recorre cada fila (recurso) de la matriz
    for fila in matriz:
        nombre = fila[0]
        horas_diarias = fila[1:]          # Lunes a Viernes
        total, clasificacion = calcular_jornada(horas_diarias)

        print(f"{nombre:<20}{total:>12}   {clasificacion:<18}")

        if clasificacion == "Sobretiempo":
            cantidad_sobretiempo += 1

    print("-" * 62)
    print(f"Recursos en sobretiempo: {cantidad_sobretiempo} de {len(matriz)}")
    print("=" * 62)


def main():
    mostrar_informe(horas_equipo)


if __name__ == "__main__":
    main()
