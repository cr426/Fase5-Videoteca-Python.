# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 4: Videoteca Digital
# ==============================================================================

def contar_titulos_destacados(catalogo, calificacion_minima, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta cuántos títulos cumplen
    simultáneamente con una calificación mínima y un año de lanzamiento límite.
    """
    contador = 0
    
    # Recorremos cada fila (película) dentro de la matriz
    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # Lógica de negocio: cumplir ambos criterios al mismo tiempo
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            
    return contador


def main():
    # 1. Datos iniciales: Matriz con al menos 7 títulos
    # Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.9, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Avatar: El camino del agua", 2022, 7.6, "Aventura"],
        ["Todo en todas partes al mismo tiempo", 2022, 8.1, "Acción"],
        ["Gladiador II", 2024, 7.2, "Acción"]
    ]

    # 2. Criterios de popularidad y actualidad definidos
    umbral_calificacion = 8.0
    anio_limite = 2020

    # 3. Llamado a la función modular
    total_cumplen = contar_titulos_destacados(
        catalogo_videoteca, 
        umbral_calificacion, 
        anio_limite
    )

    # 4. Salida de resultados
    print("=== REPORTE DE VIDEOTECA DIGITAL ===")
    print(f"Criterios evaluados: Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
    print(f"Total de títulos que cumplen con ambos criterios: {total_cumplen}")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
