import os
import json
import datetime
import pyfiglet
from colorama import Fore, Style, init
from art import art
import cowsay
from openpyxl import Workbook
init()

def fn_cargar_datos_lst(archivo_str):
    """Carga una lista desde un archivo JSON.

    Si el archivo está vacío, no existe o no contiene
    un JSON válido, devuelve una lista vacía.

    Args:
        archivo_str (str): Ruta del archivo JSON que se va a leer.

    Returns:
        list: Datos leídos del archivo JSON o una lista vacía.
    """
    try:
        #Abre el archivo JSOn en modo lectura
        with open(archivo_str, "r", encoding="utf-8") as x:

            #Lee el contenido del archivo
            contenido_str = x.read()

            #Comprueba si el archivo no esta vacío
            if contenido_str.strip() != "":
                datos_lst = json.loads(contenido_str)

                return datos_lst

            #Si el archivo esta vacío devuelve una lista vacía
            return []

    #Si el archivo no existe devuelve una lista vacía
    except FileNotFoundError:
        return []

    #Si el archivo contenie un JSON no válido devuelve una lista vacía
    except json.JSONDecodeError:
        return []


def fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str):
    """Guarda los datos de las listas en sus respectivos archivos JSON.

    Args:
        historial_lst (list): Lista con los registros del historial.
        piezas_lst (list): Lista con las piezas registradas.
        ventas_lst (list): Lista con las ventas realizadas.
        archivo_historial_str (str): Ruta del archivo JSON del historial.
        archivo_piezas_str (str): Ruta del archivo JSON de las piezas.
        archivo_ventas_str (str): Ruta del archivo JSON de las ventas.
    
    Returns:
        None
    """
    #Guarda los registros del historial en su archivo JSON
    with open(archivo_historial_str, "w", encoding="utf-8") as x:
        json.dump(historial_lst, x, indent=4, ensure_ascii=False)

    #Guarda las piezas registradas en su archivo JSON
    with open(archivo_piezas_str, "w", encoding="utf-8") as x:
        json.dump(piezas_lst, x, indent=4, ensure_ascii=False)

    #Guarda las ventas realizadas en su archivo JSON
    with open(archivo_ventas_str, "w", encoding="utf-8") as x:
        json.dump(ventas_lst, x, indent=4, ensure_ascii=False)


def fn_buscar_pieza_porID_dict(piezas_lst, id_pieza_int):
    """Busca una pieza en la lista mediante su id.

    Recorre la lista de piezas y devuelve el diccionario
    correspondiente a la pieza del id indicado.

    Args:
        piezas_lst (list): Lista de piezas en la que se realizará la búsqueda.
        id_pieza_int (int): Identificador de la pieza que se desea encontrar.

    Returns:
        dict | None: Diccionario de la pieza encontrada o None si no existe.
    """
    #Comprobar longitud de piezas lista.
    if len(piezas_lst) == 0: 
        print("No hay piezas registradas.")
        return 

    encontrado_bool=False

    #Recorre piezas lista y si el ID coincide devuelve el diccionario.
    for pieza_dict in piezas_lst:
        if pieza_dict["id_pieza"] == id_pieza_int:
            encontrado_bool = True
            return pieza_dict
        
    #Si no encuentra el id no devuelve nada.
    if encontrado_bool is False: 
        print("Pieza no encontrada.")
        return None 


def fn_crear_registro_historial_dict(accion_str, id_pieza_int, nombre_pieza_str):
    """Crea un diccionario con la información de una acción realizada.

    Genera un registro del historial con la fecha y hora actuales,
    el tipo de acción realizada y los datos de la pieza correspondiente.

    Args:
        accion_str (str): Descripción de la acción realizada.
        id_pieza_int (int): Identificador de la pieza relacionada con la acción.
        nombre_pieza_str (str): Nombre de la pieza relacionada con la acción.

    Returns:
        dict: Diccionario con los datos del registro del historial.
    """
    #historial_dict = {fecha, "acción": ("pieza añadida/pieza modificada/venta realizada"), id_pieza, nombre_pieza}
    fecha_str = datetime.datetime.now().strftime("%x %X")
    registro_historial_dict = {
        "fecha" : fecha_str,
        "accion" : accion_str,
        "id_pieza" : id_pieza_int,
        "nombre_pieza" : nombre_pieza_str
    }
    return registro_historial_dict


def fn_registrar_pieza(piezas_lst, historial_lst):
    """Registra una nueva pieza en la lista de piezas.

    Solicita los datos necesarios de la pieza y la incorpora
    a la lista si los datos introducidos son válidos.
    También registra la acción realizada en el historial.
    
    Args:
        piezas_lst (list): Lista de piezas donde se añadirá la nueva pieza.
        historial_lst (list): Lista donde se registrará la acción realizada.
    
    Returns:
        None
    """
    print("=== REGISTRAR PIEZA ===")
    nombre_pieza_str = input("\nNombre de la pieza: ").strip().title()
    if not nombre_pieza_str:
        print("ERROR. El nombre no puede estar vacío.")
    else:
        try:
            precio_unidad_float = float(input("Precio por unidad (€): ").strip().replace(",", "."))
            cantidad_int = int(input("Existencias iniciales: ").strip())
            if precio_unidad_float <= 0:
                print("ERROR. El precio debe ser mayor que cero.")
            elif cantidad_int < 0:
                print("ERROR. Las existencias no pueden ser negativas.")
            else:
                id_pieza_int = 1
                for pieza in piezas_lst:
                    if pieza.get("id_pieza", 0) >= id_pieza_int:
                        id_pieza_int = pieza["id_pieza"] + 1
                piezas_lst.append({
                    "id_pieza": id_pieza_int,
                    "nombre_pieza": nombre_pieza_str,
                    "precio_unidad": round(precio_unidad_float, 2),
                    "cantidad": cantidad_int
                })
                historial_lst.append(fn_crear_registro_historial_dict("Pieza añadida", id_pieza_int, nombre_pieza_str))
                print(f"Pieza registrada correctamente (ID {id_pieza_int}).")
        except ValueError as error:
            print("ERROR. Datos no válidos:", error)


def fn_consultar_piezas(piezas_lst):
    """Muestra todas las piezas registradas.

    Args:
        piezas_lst (list): Lista de piezas que se van a consultar.

    Returns:
        None
    """
    #Comprueba si hay piezas en la lista. 
    if len(piezas_lst) == 0:
        print("No hay piezas registradas.")
        return 

    print("=== LISTA DE PIEZAS ===")

    #Muestra los datos de las piezas registradas. 
    for pieza_dict in piezas_lst:
        print()
        for clave, valor in pieza_dict.items():
            print(clave, ":", valor)
        print()
        print("----------------------------------------")


def fn_buscar_pieza(piezas_lst):
    """Busca una pieza por su id o parte de su nombre.

    Args:
        piezas_lst (list): Lista de piezas en la que se realizará la búsqueda.

    Returns:
        None
    """
    if len(piezas_lst) == 0:
        print("\nNo hay piezas disponibles.")
        print("Volviendo al menú principal...")
        return

    print("=== BUSCAR PIEZA ===")

    busqueda_str = input("\nIntroduce el ID de la pieza o parte de su nombre: ").strip().lower()

    encontrado_bool = False

    #Recorre las piezas de la lista de piezas y muestra las que coinciden con el id o parte del nombre
    for pieza in piezas_lst:
        print()
        if str(pieza["id_pieza"]) == busqueda_str or busqueda_str in pieza["nombre_pieza"].lower():
            encontrado_bool = True

            for x, y in pieza.items():
                print(x, ":", y)
            print()
            print("----------------------------------------")

    #Si no muestra un mensaje
    if encontrado_bool is False:
        print("\nPieza no encontrada.")


def fn_modificar_pieza(piezas_lst, historial_lst):
    """Modifica el precio y la cantidad de una pieza existente.

    Solicita el id de la pieza y permite actualizar
    únicamente su precio y su cantidad. También
    registra la modificación en el historial.

    Args:
        piezas_lst (list): Lista de piezas que contiene la pieza que se modificará.
        historial_lst (list): Lista donde se registrará la acción realizada.

    Returns:
        None
    """
    print("=== MODIFICAR PRECIO Y EXISTENCIAS ===")

    try:
        id_pieza_int = int(input("\nIntroduce el ID de la pieza: ").strip())
    except ValueError:
        print("ERROR. El ID debe ser un número entero.")
    else:
        pieza_dict = fn_buscar_pieza_porID_dict(piezas_lst, id_pieza_int)
        if pieza_dict is None:
            print("ERROR. No existe una pieza con ese ID.")
        else:
            print(f"{pieza_dict["nombre_pieza"]} | Precio actual: {pieza_dict["precio_unidad"]} € | Existencias: {pieza_dict["cantidad"]}")
            try:
                precio_input = input("Nuevo precio (€), INTRO para mantener lo mismo: ").strip()
                cantidad_input = input("Nuevas existencias, Pulsa INTRO para mantener lo mismo: ").strip()
                nuevo_precio = pieza_dict["precio_unidad"] if not precio_input else float(precio_input.replace(",", "."))
                nueva_cantidad = pieza_dict["cantidad"] if not cantidad_input else int(cantidad_input)
                if nuevo_precio <= 0:
                    print("ERROR. El precio debe ser mayor que cero.")
                elif nueva_cantidad < 0:
                    print("ERROR. Las existencias no pueden ser negativas.")
                elif not precio_input and not cantidad_input:
                    print("No se ha realizado ningún cambio.")
                else:
                    pieza_dict["precio_unidad"] = round(nuevo_precio, 2)
                    pieza_dict["cantidad"] = nueva_cantidad
                    historial_lst.append(fn_crear_registro_historial_dict("Pieza modificada", id_pieza_int, pieza_dict["nombre_pieza"]))
                    print("Precio y existencias actualizados correctamente.")
            except ValueError as error:
                print("ERROR. Introduce un precio válido y una cantidad entera.", error)


def fn_registrar_venta(ventas_lst, piezas_lst, historial_lst):
    """Registra una nueva venta en la lista de ventas.

    Solicita los datos necesarios de la venta y guarda
    la información correspondiente si los datos son validos.
    También registra la venta en el historial.

    Args:
        ventas_lst (list): Lista de ventas donde se añadirá la nueva venta.
        piezas_lst (list): Lista de piezas para consultar y actualizar el stock.
        historial_lst (list): Lista donde se registrará la acción realizada.

    Returns:
        None
    """
    print("=== REGISTRAR VENTAS ===")

    #Solicitar ID
    try:
        id_pieza_int = int(input("\nIntroduce el ID de la pieza: ").strip())
        pieza_dict = fn_buscar_pieza_porID_dict(piezas_lst, id_pieza_int)
        if pieza_dict is None:
            raise LookupError("ERROR. Pieza no encontrada.")
        print()
    except ValueError:
        print("ERROR. El ID tiene que ser un numero")
        print("Cancelando compra...")
        return
    except LookupError as error:
        print(error)
        print("Cancelando compra...")
        return
    else:
        print("Pieza encontrada:", pieza_dict["nombre_pieza"])

    #Solicitar Nombre Cliente
    while True:
        nombre_cliente_str = input("Introduce el nombre del cliente: ").strip().capitalize()
        if nombre_cliente_str != "":
            break
        print("ERROR. Este campo no puede estar vacio")

    #Solicitar cantidad
    print("Stock disponible: ", pieza_dict["cantidad"])
    try:
        while True:
            cantidad_int = int(input("Introduce la cantidad a comprar de esa pieza: ").strip())
            if cantidad_int <= 0:
                print("ERROR. No se puede comprar 0 o un numero negativo.")
                print("Introduce un valor valido")
            elif pieza_dict["cantidad"] < cantidad_int:
                raise ValueError("No hay stock suficiente.")
            else:
                break
            
    except ValueError as error:
        print("ERROR.", error)
        print("Cancelando compra...")
        return

    #Calcular precio
    precio_unidad_float = pieza_dict["precio_unidad"]
    precio_total_flt = round(precio_unidad_float * cantidad_int,2)

    #Confirmación de compra
    os.system('cls' if os.name == 'nt' else 'clear')
    while True:
        print("=Detalles de la compra=")
        print("Cliente:",nombre_cliente_str)
        print("Pieza:",pieza_dict["nombre_pieza"])
        print("Cantidad comprada:", cantidad_int)
        print("Precio total:", precio_total_flt, "€")
        respuesta_str = input("¿Deseas confirmar la compra? (y/n): ")
        if respuesta_str == "y":
            break
        elif respuesta_str == "n":
            return
        print("ERROR. Respuesta no valida")

    #Crear diccionario venta
    venta_dict = {
        "fecha" : datetime.datetime.now().strftime("%x %X"),
        "cliente" : nombre_cliente_str,
        "id_pieza" : pieza_dict["id_pieza"],
        "nombre_pieza" : pieza_dict["nombre_pieza"],
        "cantidad" : cantidad_int,
        "precio_unidad" : precio_unidad_float,
        "total" : precio_total_flt
    }

    #Guardamos la nueva venta y actualizamos el stock
    ventas_lst.append(venta_dict)
    pieza_dict["cantidad"] -= cantidad_int

    #Guardamos el nuevo historial
    historial_dict = fn_crear_registro_historial_dict("Venta realizada", id_pieza_int, pieza_dict["nombre_pieza"])
    historial_lst.append(historial_dict)

    #Print final de confirmacion de compra
    print("\nVenta realizada correctamente\n")
    print("Stock restante:",pieza_dict["cantidad"])
    print("\nVolviendo al menu principal...")


def fn_exportar_informe(historial_lst, archivo_informe_str):
    """Exporta los registros del historial a un archivo TXT.

    Genera un informe TXT con la información de las acciones
    realizadas y almacenadas en el historial.

    Args:
        historial_lst (list): Lista con los registros del historial.
        archivo_informe_str (str): Ruta del archivo TXT donde se guardará el informe.

    Returns:
        None
    """
    #Comprueba si existen registros en el historial
    if len(historial_lst) == 0:
        print("\nNo hay registros en el historial.")
        print("Volviendo al menú principal...")
        return
    
    print("\nExportando informe...")

    #Abre el archivo TXT en modo escritura
    with open(archivo_informe_str, "w", encoding="utf-8") as x:
        x.write("INFORME DEL HISTORIAL")
        x.write("\n========================================\n")

        #Recorre los registros del historial y escribe los datos
        for registro in historial_lst:
            x.write("\nFecha: " + str(registro["fecha"]) + "\n")
            x.write("Acción: " + str(registro["accion"]) + "\n")
            x.write("ID pieza: " + str(registro["id_pieza"]) + "\n")
            x.write("Nombre pieza: " + str(registro["nombre_pieza"]) + "\n")
            x.write("\n----------------------------------------\n")

        x.write("========================================\n")
        x.write("FIN DEL INFORME\n")

    print("\nInforme exportado correctamente.")


def fn_exportar_excel(piezas_lst, excel_str):
    """
    Exporta las piezas registradas a un archivo Excel.

    Args:
        piezas_lst (list): Lista de piezas registradas.
        archivo_excel_str (str): Ruta del archivo Excel.

    Returns:
        None
    """

    if len(piezas_lst) == 0:
        print("No hay piezas en el inventario.")
        return

    #Creamos un libro de excel vacio y lo guardamos en una variable
    libro = Workbook()

    #Cogemos la primera hoja que se ha creado en el excel para trabajar en ella
    hoja = libro.active
    hoja.title = "Piezas Inventario"
    #Creamos el encabezado del excel
    hoja.append(["ID", "Nombre", "Precio Unidad (€)", "Existencias"])
    #Recorremos todas las piezas y las vamos añadiendo en cada fila
    for pieza_dict in piezas_lst:
        hoja.append([pieza_dict["id_pieza"], pieza_dict["nombre_pieza"], pieza_dict["precio_unidad"], pieza_dict["cantidad"]])

    #Para poner mas bonito el excel y darle mas espacio a cada columna
    hoja.column_dimensions["A"].width = 10
    hoja.column_dimensions["B"].width = 30
    hoja.column_dimensions["C"].width = 22
    hoja.column_dimensions["D"].width = 15
    
    try:
        print("Exportando excel...")
        libro.save(excel_str)
        print("Excel exportado correctamente!")
    except:
        print("Ha ocurrido un error, no se ha podido generar el excel.")
    finally:
        input("\nPulse ENTER para volver al menú principal...")
        os.system('cls' if os.name == 'nt' else 'clear')
    return
                    

def fn_menu():
    """Muestra el menú principal y gestiona las opciones del programa.

    Carga los datos de los archivos JSON al iniciar el programa y permite
    registrar, consultar, buscar y modificar piezas, registrar ventas
    y exportar el informe.

    Guarda los datos correspondientes después de realizar operaciones
    que modifican la información.

    Returns:
        None
    """

    #Variables de los archivos JSON y TXT
    archivo_historial_str = "historial.json"
    archivo_piezas_str = "piezas.json"
    archivo_ventas_str = "ventas.json"
    archivo_informe_str = "informe.txt"

    #Cargamos los datos guardados en los archivos JSON en sus variables correspondientes
    historial_lst = fn_cargar_datos_lst(archivo_historial_str)
    piezas_lst = fn_cargar_datos_lst(archivo_piezas_str)
    ventas_lst = fn_cargar_datos_lst(archivo_ventas_str)

    #El menú se repite hasta que se seleccione la opción de salir.
    while True:
        print()

        ### TÍTULO DEL PROGRAMA ###
        #Genera el título KACHOW con la fuente slant mediante pyfiglet
        font = pyfiglet.figlet_format("KACHOW", font="slant")

        #Define el color rojo y el brillo del título mediante colorama
        color = Fore.RED + Style.BRIGHT

        #Muestra el título con el formato aplicado
        print(color + font)

        #Restablece los colores y estilos
        print(Style.RESET_ALL)

        print("1. Registrar una pieza")
        print("2. Consultar piezas")
        print("3. Buscar una pieza")
        print("4. Modificar una pieza")
        print("5. Registrar una venta")
        print("6. Exportar informe")
        print("7. Exportar excell")
        print("0. Salir")
        print()

        opcion_str = input("Seleccione una opción: ").strip()

        #Intenta convertir la opción intrudicida en un integer
        try:
            opcion_int = int(opcion_str)

        #Si se produce un error de valor: muestra un mensaje y repite el bucle
        except ValueError:
            cowsay.cow("Debes introducir un número.")
            continue

        match opcion_int:
            case 1:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_registrar_pieza(piezas_lst, historial_lst)
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)
                input("\nPulse ENTER para volver al menú principal...")
                os.system('cls' if os.name == 'nt' else 'clear')

            case 2:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_consultar_piezas(piezas_lst)
                input("\nPulse ENTER para volver al menú principal...")
                os.system('cls' if os.name == 'nt' else 'clear')

            case 3:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_buscar_pieza(piezas_lst)
                input("\nPulse ENTER para volver al menú principal...")
                os.system('cls' if os.name == 'nt' else 'clear')

            case 4:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_modificar_pieza(piezas_lst, historial_lst)
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)
                input("\nPulse ENTER para volver al menú principal...")
                os.system('cls' if os.name == 'nt' else 'clear')

            case 5:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_registrar_venta(ventas_lst, piezas_lst, historial_lst)
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)
                input("\nPulse ENTER para volver al menú principal...")
                os.system('cls' if os.name == 'nt' else 'clear')

            case 6:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_exportar_informe(historial_lst, archivo_informe_str)
                input("\nPulse ENTER para volver al menú principal...")
                os.system('cls' if os.name == 'nt' else 'clear')

            case 7:
                os.system('cls' if os.name == 'nt' else 'clear')
                fn_exportar_excel(piezas_lst, "inventario.xlsx")

            case 0:
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)
                print("Datos guardados correctamente.")
                print("Saliendo...", art("formula 1 car"), "\n")
                break

            case _:
                cowsay.cow("Opción no válida. ¡Jiji!")

fn_menu()