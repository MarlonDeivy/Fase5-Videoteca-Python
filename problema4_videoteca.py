# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Problema 4: Videoteca Digital
# Estudiante: Marlon Deivy Marroquín Viveros 
# Universidad Nacional Abierta y a Distancia - UNAD 

def contar_titulos_destacados(catalogo, calificacion_minima, anio_limite):
    """
    Recorre la matriz de la videoteca y cuenta cuántos títulos cumplen
    simultáneamente con la calificación mínima y el año límite establecidos.
    """
    contador = 0
    
    # Estructura de repetición para recorrer cada fila (película) de la matriz
    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # Estructura de control condicional (se deben cumplir ambas condiciones)
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            print(f" -> Cumple: {titulo} ({anio}) - Calificación: {calificacion} - Género: {genero}")
            
    return contador


def main():
    # Matriz con 8 títulos (el requisito pide al menos 7)
    # Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["El Padrino", 1972, 9.2, "Drama"],
        ["Oppenheimer", 2023, 8.5, "Biografía"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Todo en todas partes al mismo tiempo", 2022, 7.9, "Aventura"],
        ["Batman: El caballero de la noche", 2008, 9.0, "Acción"],
        ["Intensamente 2", 2024, 7.8, "Animación"]
    ]

    print("=== SISTEMA DE CONSULTA - VIDEOTECA DIGITAL ===\n")

    # Definición de criterios de popularidad y actualidad
    umbral_calificacion = 8.0
    anio_minimo = 2020

    print(f"Criterios de búsqueda:")
    print(f"- Calificación mayor o igual a: {umbral_calificacion}")
    print(f"- Año de lanzamiento mayor o igual a: {anio_minimo}\n")
    print("Títulos encontrados que cumplen ambos criterios:")

    # Llamado a la función
    total_cumplen = contar_titulos_destacados(videoteca, umbral_calificacion, anio_minimo)

    # Salida final solicitada
    print("\n------------------------------------------------")
    print(f"Número total de títulos que cumplen con ambos criterios: {total_cumplen}")
    print("------------------------------------------------")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
