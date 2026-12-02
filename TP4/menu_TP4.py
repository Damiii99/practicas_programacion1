from funciones_TP4 import (
    CANTIDAD_NOTAS,
    solo_numeros,
    validacion_legajo,
    pedir_orden,
    cargar_desde_csv,
    cargar_manual,
    normalizar_estudiante,
    promedios_notas,
    ordenar_por_promedio,
    filtrar,
    contar_notas,
    buscar_estudiante,
    promedios_calculados,
    mostrar_encabezado,
    mostrar_estudiante,
    mostrar_estudiantes,
    mostrar_materias_mayor_promedio,
    mostrar_conteo_notas,
    guardar_json,
)


def pedir_entero_en_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un número entero que esté dentro del rango indicado.
    
    args:
        mensaje (str): mensaje a mostrar al usuario.
        minimo (int): valor mínimo permitido.
        maximo (int): valor máximo permitido.
    """
    dato = input(mensaje).strip()
    valido = solo_numeros(dato)

    while valido == False or int(dato) < minimo or int(dato) > maximo:
        print(f"ERROR: ingresá un número entero entre {minimo} y {maximo}.")
        dato = input(mensaje).strip()
        valido = solo_numeros(dato)

    return int(dato)


def opcion_cargar_csv(estudiantes: list) -> None:
    """
    Carga los datos desde un archivo CSV.
    
    args:
        estudiantes (list): lista de estudiantes a cargar.
    """
    print("\n--- CARGA DESDE CSV ---")
    ruta = input("Nombre del archivo CSV (ej: estudiantes.csv): ").strip()
    cargar_desde_csv(estudiantes, ruta)


def opcion_cargar_manual(estudiantes: list) -> None:
    """
    Carga los datos manualmente.
    
    args:
        estudiantes (list): lista de estudiantes a cargar.
    """
    print("\n--- CARGA MANUAL ---")
    cargar_manual(estudiantes)


def opcion_normalizar(estudiantes: list) -> None:
    """
    Normaliza los datos de texto a mayúsculas.
    
    args:
        estudiantes (list): lista de estudiantes a normalizar.
    """
    
    estudiantes[:] = normalizar_estudiante(estudiantes)
    print(f"\nDatos de texto normalizados a mayúsculas en {len(estudiantes)} estudiantes.")


def opcion_mostrar_datos(estudiantes: list) -> None:
    """
    Muestra todos los datos de los estudiantes.

    Args:
        estudiantes (list): lista de estudiantes a mostrar.
    """
    print("\n--- LISTA DE ESTUDIANTES ---")
    mostrar_estudiantes(estudiantes)


def opcion_calcular_promedios(estudiantes: list) -> None:
    """
    Calcula los promedios de las notas de los estudiantes.

    Args:
        estudiantes (list): lista de estudiantes a procesar.
    """
    estudiantes[:] = promedios_notas(estudiantes)
    print(f"\nPromedios calculados para {len(estudiantes)} estudiantes.")


def opcion_ordenar_por_promedio(estudiantes: list) -> None:
    """
    ordena los estudiantes por promedio y los muestra.

    args:
        estudiantes (list): lista de estudiantes a ordenar.
    """
    print("\n--- ORDENAR POR PROMEDIO ---")
    orden = pedir_orden()
    ordenar_por_promedio(estudiantes, orden)
    print()
    mostrar_estudiantes(estudiantes)


def opcion_filtrar_menores_a_cuatro(estudiantes: list) -> None:
    """
    Muestra los estudiantes con promedio menor a 4.

    args:
        estudiantes (list): lista de estudiantes a filtrar.
    """
    print("\n--- ESTUDIANTES CON PROMEDIO MENOR A 4 ---")
    filtrar(estudiantes)


def opcion_materia_mayor_promedio(estudiantes: list) -> None:
    """
    Muestra la/s materia/s con mayor promedio general.

    args:
        estudiantes (list): lista de estudiantes a procesar.    
    """
    print()
    mostrar_materias_mayor_promedio(estudiantes)


def opcion_buscar_por_legajo(estudiantes: list) -> None:
    """
    Busca un estudiante por legajo y lo muestra si se encuentra.

    args:
        estudiantes (list): lista de estudiantes a buscar.
    """
    print("\n--- BUSCAR POR LEGAJO ---")
    dato = input("Legajo (5 cifras): ").strip()

    while validacion_legajo(dato) == False:
        print("ERROR: legajo inválido")
        dato = input("Legajo a buscar (5 cifras): ").strip()

    legajo = int(dato)
    posicion = buscar_estudiante(estudiantes, legajo)

    if posicion == -1:
        print(f"No se encontró ningún estudiante con el legajo {legajo}.")
    else:
        print("\nEstudiante encontrado:")
        mostrar_encabezado()
        mostrar_estudiante(estudiantes[posicion])


def opcion_contar_notas(estudiantes: list) -> None:
    """
    cuenta cuántas veces se repite cada nota en una materia y lo muestra.

    args:
        estudiantes (list): lista de estudiantes a procesar.    
    """
    print("\n--- REPETICIÓN DE NOTAS POR MATERIA ---")
    numero = pedir_entero_en_rango(
        f"Materia (1 a {CANTIDAD_NOTAS}): ",
        1,
        CANTIDAD_NOTAS,
    )
    indice = numero - 1
    conteo = contar_notas(estudiantes, indice)
    mostrar_conteo_notas(conteo, indice)


def opcion_guardar_json(estudiantes: list) -> None:
    """
    guarda los datos de los estudiantes en un archivo JSON.

    args:
        estudiantes (list): lista de estudiantes a guardar.
    """
    print("\n--- GUARDAR EN JSON ---")
    ruta = input("Nombre del archivo JSON (ej: estudiantes.json): ").strip()

    if guardar_json(estudiantes, ruta):
        print(f"Se guardaron {len(estudiantes)} estudiantes en '{ruta}'.")
    else:
        print(f"ERROR: no se pudo guardar el archivo '{ruta}'.")


def menu() -> None:
    estudiantes = []

    while True:
        print("\n\tMENÚ DE DATOS DE ESTUDIANTES")
        print(" 1. Cargar los datos desde un archivo CSV")
        print(" 2. Cargar los datos manualmente")
        print(" 3. Normalizar los datos de texto a mayúsculas")
        print(" 4. Mostrar todos los datos")
        print(" 5. Calcular el promedio de cada estudiante")
        print(" 6. Ordenar y mostrar por promedio")
        print(" 7. Mostrar los estudiantes con promedio menor a 4")
        print(" 8. Mostrar la/s materia/s con mayor promedio general")
        print(" 9. Buscar un estudiante por legajo")
        print("10. Contar cuántas veces se repite cada nota en una materia")
        print("11. Guardar los datos en un archivo JSON")
        print("12. Salir del programa\n")

        opcion = pedir_entero_en_rango("Elegí una opción: ", 1, 12)

        if opcion in (3, 4, 5, 6, 7, 8, 9, 10, 11) and len(estudiantes) == 0:
            print("\nERROR: primero tenés que cargar los datos (opción 1 o 2).")

        elif opcion in (6, 7, 9) and not promedios_calculados(estudiantes):
            print("\nERROR: primero tenés que calcular los promedios (opción 5).")

        else:
            match opcion:
                case 1:
                    opcion_cargar_csv(estudiantes)
                case 2:
                    opcion_cargar_manual(estudiantes)
                case 3:
                    opcion_normalizar(estudiantes)
                case 4:
                    opcion_mostrar_datos(estudiantes)
                case 5:
                    opcion_calcular_promedios(estudiantes)
                case 6:
                    opcion_ordenar_por_promedio(estudiantes)
                case 7:
                    opcion_filtrar_menores_a_cuatro(estudiantes)
                case 8:
                    opcion_materia_mayor_promedio(estudiantes)
                case 9:
                    opcion_buscar_por_legajo(estudiantes)
                case 10:
                    opcion_contar_notas(estudiantes)
                case 11:
                    opcion_guardar_json(estudiantes)
                case 12:
                    print("Saliendo del programa...")
                    break


if __name__ == "__main__":
    menu()