def fn_test_verdadero_falso():
    return

def fn_test_opcion_multiple():
    return

def main():
    while True:
        print("=====SELECCIONE UNA OPCION=====")
        print("1) Verdadero/Falso")
        print("2) Opción multiple")
        print("0) Cerrar el programa")
        opcion_int = input("Selecciones una opcion: ").strip()
        match opcion_int:
            case "1":
                print("Test de V/F")
                fn_test_verdadero_falso()
            case "2":
                print("Test opcion multiple")
            case "0":
                print("Cerrando juego...")
                break
            case _:
                print("ERROR. Seleccione una opcion valida")
        return

main()