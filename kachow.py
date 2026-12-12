import json
import datetime

def fn_cargar_datos(archivo_str):
    print("WIP")


def fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str):
    print("WIP")


def fn_registrar_pieza(piezas_lst):
    print("WIP")


def fn_consultar_piezas(piezas_lst):
    print("WIP")


def fn_buscar_pieza(piezas_lst):
    print("WIP")


def fn_modificar_pieza(piezas_lst):
    print("WIP")


def fn_registrar_venta(ventas_lst):
    print("WIP")


def fn_exportar_informe(historial_lst):
    print("WIP")


def fn_menu():

    #Variables de los archivos JSON y TXT
    archivo_historial_str = "historial.json"
    archivo_piezas_str = "piezas.json"
    archivo_ventas_str = "ventas.json"
    archivo_informe_str = "informe.txt"

    historial_lst = fn_cargar_datos(archivo_historial_str)
    piezas_lst = fn_cargar_datos(archivo_piezas_str)
    ventas_lst = fn_cargar_datos(archivo_ventas_str)

    while True:
        print("""
        ==== KACHOW ====
        1. Registrar una pieza
        2. Consultar piezas
        3. Buscar una pieza
        4. Modificar una pieza
        5. Registrar una venta
        6. Exportar informe
        0. Salir
        """)

        opcion_str = input("Seleccione una opción: ").strip()

        try:
            opcion_int = int(opcion_str)

        except ValueError:
            print("Debes introducir un número.")
            continue

        match opcion_int:
            case 1:
                fn_registrar_pieza(piezas_lst)
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)

            case 2:
                fn_consultar_piezas(piezas_lst)

            case 3:
                fn_buscar_pieza(piezas_lst)

            case 4:
                fn_modificar_pieza(piezas_lst)
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)

            case 5:
                fn_registrar_venta(ventas_lst)
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)

            case 6:
                fn_exportar_informe(historial_lst, archivo_informe_str)

            case 0:
                fn_guardar_datos(historial_lst, piezas_lst, ventas_lst, archivo_historial_str, archivo_piezas_str, archivo_ventas_str)
                print("Datos guardados.")
                print("Saliendo...")
                break

            case _:
                print("Opción no válida.")

fn_menu()