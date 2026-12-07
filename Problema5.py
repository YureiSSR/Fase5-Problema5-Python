# Fundamentos de Programación - Fase 5
# Problema 5: clasificación de la jornada laboral

LIMITE_HORAS = 40


def clasificar_jornada(horas):
    """Devuelve el total semanal y la clasificación de la jornada."""
    total = 0
    for hora in horas:
        total += hora

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def main():
    # Cada fila contiene nombre y horas de lunes a viernes.
    recursos = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Carlos", 9, 9, 8, 9, 8],
        ["Laura", 7, 8, 7, 8, 7],
        ["Andrés", 8, 8, 8, 8, 9]
    ]

    print("INFORME DE HORAS LABORALES")
    print(f"{'Nombre':<15}{'Total horas':<15}Clasificación")
    print("-" * 50)

    for recurso in recursos:
        nombre = recurso[0]
        total, clasificacion = clasificar_jornada(recurso[1:])
        print(f"{nombre:<15}{total:<15}{clasificacion}")


if __name__ == "__main__":
    main()
