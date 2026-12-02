import json

# CONSTANTES

MAX_ESTUDIANTES = 1000
CANTIDAD_NOTAS = 5      

CAMPOS_CSV = 3 + CANTIDAD_NOTAS + 1

#VALIDACIONES

def solo_numeros(dato: str) -> bool:
    """
    Verifica si corresponde únicamente a dígitos (0-9).

    Args:
        dato (str): texto a evaluar.
    """
    validacion = False

    if dato == "":
        validacion = False
    
    for caracter in dato:
        if ord(caracter) >= 48 and ord(caracter) <= 57: 
            validacion = True
        else:
            validacion = False
            break

    return validacion
    
def validacion_letra(caracter: str) -> bool:
    """
    Verifica que un carácter sea una letra (A-Z o a-z).

    Args:
        caracter (str): carácter a evaluar.
    """
    retorno = False
      
    codigo = ord(caracter)
    if codigo >= 65 and codigo <= 90:  
        retorno = True
    elif codigo >= 97 and codigo <= 122:
        retorno = True
    
    return retorno


def validacion_legajo(legajo: str) -> bool:
    """
    Verifica que el legajo sea un entero de exactamente 5 cifras.

    Args:
        legajo (str): legajo ingresado como texto.
    """
    retorno = False
    if solo_numeros(legajo):
        if len(legajo) == 5 and int(legajo) >= 10000:
            retorno = True
    return retorno


def legajo_repetido(estudiantes: list, legajo: int) -> bool:
    """
    Evita legajos duplicadosS
    Args:
        estudiantes (list): lista de diccionarios de estudiantes cargados.
        legajo(int): el legajo si ya esta cargado o no
    """
    for estudiante in estudiantes:
        if estudiante["legajo"] == legajo:
            return True
    return False


def validacion_nombre(nombre: str) -> bool:
    """
    Verifica que el nombre contenga solo letras y espacios simples

    Args:
        nombre (str): nombre y apellido ingresado.
    """
    hay_letra = False

    for caracter in nombre:
        if validacion_letra(caracter) == True:
            hay_letra = True
        elif caracter != " ":
            hay_letra = False
            break

    return hay_letra


def validacion_genero(genero: str) -> bool:
    """
    Verifica que el género sea uno de los permitidos: 'F', 'M' o 'X'.

    Args:
        genero (str): género ingresado.
    """

    if len(genero) == 1:
        letra = genero.upper()
        if letra == "F" or letra == "M" or letra == "X":    
            return True 

    return False

def validacion_nota(nota: str) -> bool:
    """
    Verifica que una nota sea un entero entre NOTA_MIN (1) y NOTA_MAX (10).

    Args:
        nota (str): nota ingresada como texto.
    """

    retorno = False
    if solo_numeros(nota):
        if int(nota) >= 1 and int(nota) <= 10:
            retorno = True
    return retorno

def validacion_orden(orden: str) -> bool:
    """
    Verifica que el criterio de ordenamiento sea 'ASC' o 'DESC'.

    Args:
        orden (str): orden ingresado (ya en mayúsculas).
    """
    retorno = False
    if orden == "ASC" or orden == "DESC":
        retorno = True
    return retorno


# PEDIDO DE DATOS

def pedir_legajo(estudiantes: list) -> int:
    """
    Pide un legajo de 5 cifras y repite hasta que sea válido.

    Args:
        mensaje (str, opcional): texto a mostrar. Por defecto "Legajo (5 cifras): ".
            Se puede cambiar para reutilizar la función (ej: en la búsqueda).
    """
    validacion = False
    legajo = 0

    while validacion == False:
        dato = input("Legajo (5 cifras): ").strip()
        validacion = validacion_legajo(dato)

        if validacion == True:
            legajo = int(dato)

            if legajo_repetido(estudiantes, legajo) == True:
                validacion = False
                print("ERROR: legajo repetido")
        else:
            print("ERROR: legajo inválido") 
            
    return legajo

def pedir_nombre() -> str:
    """
    Pide nombre y apellido (solo letras y espacios) y repite hasta que sea válido.
    """
    validacion = False
    nombre = ""
    while validacion == False:
        nombre = input("Nombre y apellido: ").strip()
        validacion = validacion_nombre(nombre)
        if validacion == False:
            print("ERROR: dato invalido")
        
    return nombre

def pedir_genero() -> str:
    """
    Pide el género (F, M o X). Acepta minúsculas y las pasa a mayúscula.
    """
    validacion = False
    genero = ""
    while validacion == False:
        genero = input("Género (F / M / X): ").strip().upper()
        validacion = validacion_genero(genero)
        if validacion == False:
            print("ERROR: dato invalido")
    return genero

def pedir_nota(numero_materia: int) -> int:
    """
    Pide UNA nota (entero entre 1 y 10) de la materia indicada.

    Args:
        numero_materia (int): número de materia (1 a 5), solo para el mensaje.
    """
    validacion = False
    nota = 0
    while validacion == False:
        nota = input(f"Nota de MAT_{numero_materia} (1-10): ").strip()
        validacion = validacion_nota(nota)
        if validacion == False:
            print("ERROR: dato invalido")
    
    return int(nota)

def pedir_notas() -> list:
    """
    Pide las cantida de notas (5) una por una
    
    """
    print("Notas:")
    notas = []
    for i in range(CANTIDAD_NOTAS):
        notas.append(pedir_nota(i + 1))
    return notas

def pedir_orden() -> str:
    """
    Pide el criterio de ordenamiento: 'ASC' (ascendente) o 'DESC' (descendente).
    """
    dato = input("Orden (ASC / DESC): ").strip().upper()
    
    while validacion_orden(dato) == False:
        print("ERROR: ingresá ASC o DESC.")
        dato = input("Orden (ASC / DESC): ").strip().upper()
    
    return dato



def crear_estudiante(legajo: int, nombre: str, genero: str, notas: list) -> dict:
    """
    Arma el diccionario de un estudiante.

    Args:
        legajo (int): legajo de 5 cifras 
        nombre (str): nombre y apellido 
        genero (str): 'F', 'M' o 'X' 
        notas (list): lista de 5 enteros entre 1 y 10 
    """
    estudiante = {
        'legajo': legajo,
        'nombre': nombre,
        'genero': genero,
        'notas': notas,
        'promedio': 0.0,
    }
    
    return estudiante

# CARGAR DATOS

def fila_estudiante(linea: str):
    """
    Convierte una fila de texto del CSV en un diccionario de estudiante.

    Args:
        linea (str): una fila del archivo CSV.
    
    Returns:
        dict: el estudiante si todos los datos son válidos, None si no.
    """
    
    estudiante = None
    campos = linea.rstrip("\n").split(",")

    if len(campos) == CAMPOS_CSV:
        valido = True
        if validacion_legajo(campos[0]) == False:
            valido = False
        if validacion_nombre(campos[1]) == False:
            valido = False
        if validacion_genero(campos[2]) == False:
            valido = False
        for i in range(3, 8):
            if validacion_nota(campos[i]) == False:
                valido = False

        if valido == True:
            notas = []
            for i in range(3, 8):
                notas.append(int(campos[i]))
            estudiante = crear_estudiante(int(campos[0]), campos[1], campos[2], notas)
    
    return estudiante

def cargar_desde_csv(estudiantes: list, ruta: str) -> None:
    """
    Carga los estudiantes desde un archivo CSV y REEMPLAZA el contenido de la lista.

    Args:
        estudiantes (list): lista de diccionarios que se va a modificar.
        ruta (str): nombre o ruta del archivo CSV.

    """
    nuevos = []
    try:
        with open(ruta, "r") as archivo:
            for linea in archivo:
                if linea.strip() != "":

                    estudiante = fila_estudiante(linea)
                
                    if estudiante == None:
                        continue
                    elif legajo_repetido(nuevos, estudiante["legajo"]):
                        continue
                    elif len(nuevos) >= MAX_ESTUDIANTES:
                        continue
                    else:
                        nuevos.append(estudiante)

        if len(nuevos) == 0:
            print("El archivo no tiene estudiantes válidos. No se modificó la lista.")
        else:
            estudiantes.clear()
            estudiantes.extend(nuevos)
            print(f"Se cargaron {len(estudiantes)} estudiantes desde '{ruta}'.")
    except FileNotFoundError:
        print(f"ERROR: no se encontró el archivo '{ruta}'.")

def cargar_manual(estudiantes: list) -> None:
    """
    Pide por teclado los datos de un estudiantes y los agrega a la lista.

    Args:
        estudiantes (list): lista de diccionarios a la que se agregan los nuevos.

    """
    if len(estudiantes) >= MAX_ESTUDIANTES:
        print(f"Ya se alcanzó el máximo de {MAX_ESTUDIANTES} estudiantes.")
    else:
        legajo = pedir_legajo(estudiantes)
        nombre = pedir_nombre()
        genero = pedir_genero()
        notas = pedir_notas()
        estudiantes.append(crear_estudiante(legajo, nombre, genero, notas))
        print(f"\nSe cargó el estudiante. Total en la lista: {len(estudiantes)}")

# CONVERTIR TEXTO

def convertir_a_mayuscula(caracter: str) -> str:
    """
    Convierte UN carácter a mayúscula.

    Args:
        caracter (str): carácter a convertir.
    """
    letra = ord(caracter)
    if 97 <= letra and letra <= 122:
        caracter = chr(letra - 32)
    
    return caracter


def convertir_texto(texto: str) -> str:
    """
    Convierte un texto a mayúsculas mediante map.

    Args:
        texto (str): texto a convertir.
    """

    resultado = ""
    caracteres = map(convertir_a_mayuscula, texto)
    for i in caracteres:
        resultado += i
    return resultado


def normalizar_estudiante(estudiantes: list) -> list:
    """
    Crea una función que normaliza los datos str de un estudiante.

    Args:
        funcion: función por carácter (ej: convertir_a_mayuscula).
    """
    normalizar = list(map(
        lambda estudiantes: {
            "legajo": estudiantes["legajo"],
            "nombre": convertir_texto(estudiantes["nombre"]),
            "genero": convertir_texto(estudiantes["genero"]),
            "notas": estudiantes["notas"],
            "promedio": estudiantes["promedio"] 
        }, estudiantes))
    
    return normalizar

# CALCULO DE PROMEDIOS

calcular_promedio = lambda notas: (notas[0] + notas[1] + notas[2] + notas[3] + notas[4]) / len(notas)


def promedios_notas(estudiantes: list) -> list:
    """
    Calcula el promedio de cada estudiante con map y lo guarda en la
    clave "promedio". Modifica la lista en el lugar.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.

    returns:
        list: lista de diccionarios con los promedios calculados.
    """
    promedios_actualizados = list(map(
            lambda estudiantes: {
                "legajo": estudiantes["legajo"],
                "nombre": estudiantes["nombre"],
                "genero": estudiantes["genero"],
                "notas": estudiantes["notas"],
                "promedio": calcular_promedio(estudiantes["notas"])
            }, estudiantes))
        
    return promedios_actualizados


def filtrar(estudiantes: list) -> None:
    """
    Filtra y muestra los estudiantes con promedio menor a 4.

    Requiere que los promedios ya estén calculados (opción 5).

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.
    
    returns:
        list: lista de diccionarios con promedio menor a 4.
    """
    filtro = list(filter(lambda estudiante: estudiante["promedio"] < 4, estudiantes))
    
    if len(filtro) == 0:
        print("No hay estudiantes con promedio menor a 4.")
    else:
        mostrar_estudiantes(filtro)


def ordenar_por_promedio(estudiantes: list, orden: str) -> None:
    """
    Ordena por promedio con un algoritmo de ordenamiento por burbuja.

    Args:
        estudiantes (list): lista de diccionarios; se ordena en el lugar.
        orden (str): 'ASC' (menor a mayor) o 'DESC' (mayor a menor).
    """
    cantidad = len(estudiantes)

    for i in range(cantidad - 1):
        for j in range(cantidad - i - 1):
            intercambiar = False
            if orden == "ASC" and estudiantes[j]["promedio"] > estudiantes[j + 1]["promedio"]:
                intercambiar = True
            elif orden == "DESC" and estudiantes[j]["promedio"] < estudiantes[j + 1]["promedio"]:
                intercambiar = True

            if intercambiar == True:
                estudiantes[j], estudiantes[j + 1] = estudiantes[j + 1], estudiantes[j]


def sumar_notas_por_materia(estudiantes: list) -> list:
    """
    Suma todas las notas de cada materia, de todos los estudiantes.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.

    """
    sumas = [0] * CANTIDAD_NOTAS

    for estudiante in estudiantes:
        for i in range(CANTIDAD_NOTAS):
            sumas[i] += estudiante["notas"][i]
    
    return sumas


def contar_notas(estudiantes: list, indice_materia: int) -> list:
    """
    Cuenta cuántas veces aparece cada nota (1 a 10) en una materia.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.
        indice_materia (int): 0 para MAT_1, 1 para MAT_2, ..., 4 para MAT_5.

    """
    conteo = [0] * 10
    for i in estudiantes:
        nota = i["notas"][indice_materia]
        conteo[nota - 1] += 1
    return conteo

# BUSQUEDA

def buscar_estudiante(estudiantes: list, legajo: int) -> int:
    """
    Búsqueda secuencial de un estudiante por legajo.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.
        legajo (int): legajo a buscar.
    
    Returns:
        Retorna la posición encontrada o -1 si no existe
    """
    for i in range(len(estudiantes)):
        if estudiantes[i]["legajo"] == legajo:
            return i
    return -1


def promedios_calculados(estudiantes: list) -> bool:
    """
    Indica si todos los estudiantes tienen su promedio calculado.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.
    """
    for estudiante in estudiantes:
        if estudiante["promedio"] == 0:
            return False
    return True

# MOSTRAR DATO

def mostrar_encabezado() -> None:
    """
    Muestra el encabezado de la tabla de estudiantes:
    LEGAJO | NOMBRE | GENERO | N1 | N2 | N3 | N4 | N5 | PROM

    """
    print(f"{'LEGAJO':<8}| {'NOMBRE':<22}| {'GENERO':<7}| N1 | N2 | N3 | N4 | N5 | PROM")
    print("-" * 78)


def mostrar_estudiante(estudiante: dict) -> None:
    """
    Muestra los datos de UN estudiante en una sola línea, alineados con el encabezado.

    Args:
        estudiante (dict): diccionario con legajo, nombre, genero, notas y promedio.
    """
    print(
        f"{estudiante['legajo']:<8}| {estudiante['nombre']:<22}| {estudiante['genero']:<7}|",
        end="",
    )
    for nota in estudiante["notas"]:
        print(f" {nota:>2} |", end="")
    print(f" {estudiante['promedio']:.2f}")


def mostrar_estudiantes(estudiantes: list) -> None:
    """
    Muestra el encabezado y TODOS los estudiantes.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes.
    """
    mostrar_encabezado()
    for estudiante in estudiantes:
        mostrar_estudiante(estudiante)


def mostrar_materia(indice: int, promedio: float) -> None:
    """
    Muestra una materia con su promedio general.

    Args:
        indice (int): índice de la materia (0 a 4).
        promedio (float): promedio general de esa materia.
    """
    print(f"MATERIA_{indice + 1}: {promedio:.2f}")


def mostrar_materias_mayor_promedio(estudiantes: list) -> None:
    """
    Recorre las materias y muestra la/s de mayor promedio general.

    Args:
        estudiantes (list): lista de diccionarios de estudiantes (no vacía).
    """
    sumas = sumar_notas_por_materia(estudiantes)
    mayor = sumas[0]
    for i in sumas:
        if i > mayor:
            mayor = i

    print("Materia/s con mayor promedio general:")
    for i in range(len(sumas)):
        if sumas[i] == mayor:
            mostrar_materia(i, sumas[i] / len(estudiantes))


def mostrar_conteo_notas(conteo: list, indice_materia: int) -> None:
    """
    Muestra cuántas veces se repite cada nota (1 a 10) en una materia.

    Args:
        conteo (list): lista de 10 enteros devuelta por contar_notas().
        indice_materia (int): índice de la materia (0 a 4), para el título.
    """
    print(f"\nRepetición de notas en MATERIA_{indice_materia + 1}:")
    for i in range(len(conteo)):
        if conteo[i] > 0:
            print(f"  Nota {i + 1:>2}: {conteo[i]}")

# GUARDADO EN JSON

def guardar_json(estudiantes: list, ruta: str) -> bool:
    """
    Guarda la lista de diccionarios completa en un archivo JSON.


    Args:
        estudiantes (list): lista de diccionarios a guardar.
        ruta (str): nombre o ruta del archivo JSON de destino.

    """
    try:
        with open(ruta, "w") as archivo:
            json.dump(estudiantes, archivo, indent=4)
    except OSError:
        return False
    return True
