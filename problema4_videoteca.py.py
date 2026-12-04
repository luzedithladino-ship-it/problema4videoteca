def cumple_criterio(anio, calificacion, anio_limite, umbral):
    """Verifica que se cumplan el año y la calificación mínimos."""
    if not isinstance(anio, int):
        raise TypeError("El año debe ser un número entero.")

    if not isinstance(calificacion, (int, float)):
        raise TypeError("La calificación debe ser numérica.")

    if anio < 1888:
        raise ValueError("Año inválido.")

    if calificacion < 0 or calificacion > 10:
        raise ValueError("La calificación debe estar entre 0 y 10.")

    return anio >= anio_limite and calificacion >= umbral


def contar_titulos(peliculas, anio_limite, umbral):
    """Cuenta los títulos que cumplen ambos criterios."""
    total = 0

    for pelicula in peliculas:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if cumple_criterio(anio, calificacion, anio_limite, umbral):
            total += 1

    return total


peliculas = [
    ["Avatar", 2022, 8.5, "Ciencia ficción"],
    ["Titanic", 1997, 9.0, "Drama"],
    ["Top Gun Maverick", 2022, 8.4, "Acción"],
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Dune", 2021, 8.3, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.7, "Biográfica"],
    ["Interstellar", 2014, 8.6, "Ciencia ficción"],
]

anio_limite = 2020
umbral = 8.0

if __name__ == "__main__":
    total = contar_titulos(peliculas, anio_limite, umbral)
    print(f"Cantidad de títulos que cumplen ambos criterios: {total}")