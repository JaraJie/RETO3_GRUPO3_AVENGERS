def fn_verdadero_falso():
    print("\n===== VERDADERO O FALSO =====")
    return


def fn_tipo_test():
    print("\n===== TIPO TEST =====\n")

    print("INSTRUCCIONES:")
    print("Lee atentamente cada pregunta.")
    print("Selecciona A, B o C.")
    print("Por cada respuesta correcta conseguirás 1 punto.")
    print("Las respuestas incorrectas no suman puntos.")
    print("Al finalizar, podrás ver tu puntuación total.")
    print()
    print("¡Mucha suerte!")

    puntuacion_int = 0

    #PREGUNTA 1
    while True:
        print("1. ¿Cuáles son las cinco características de una relación laboral ordinaria?")
        print(" A) Voluntaria, por cuenta ajena, remunerada, personalísima y dependiente.")
        print(" B) Obligatoria, autónoma, gratuita, personal y dependiente.")
        print(" C) Voluntaria, por cuenta propia, remunerada, colectiva e independiente.")

        respuesta1_str = input("Seleccione una opción: ").strip().lower()

        match respuesta1_str:
            case "a":
                print("A) CORRECTA. Porque reúne las cinco características que establece el Estatuto de los Trabajadores.")
                puntos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque el trabajo no es obligatorio ni gratuito y no es autónomo.")
                break
            case "c":
                print("C) INCORRECTA. Porque la relación laboral es por cuenta ajena, personalísima y dependiente.")
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    #PREGUNTA 2
    while True:
            print("2. ¿Cuál es la norma básica del Derecho laboral?")
            print(" A) El Código Civil.")
            print(" B) El Estatuto de los Trabajadores.")
            print(" C) La Ley de Seguridad Ciudadana.")
    
            respuesta1_str = input("Seleccione una opción: ").strip().lower()
    
            match respuesta1_str:
                case "a":
                    print("A) INCORRECTA. Porque regula principalmente las relaciones civiles y no es la norma básica laboral.")
                    break
                case "b":
                    print("B) CORRECTA. Porque el Estatuto de los Trabajadores regula las condiciones de trabajo.")
                    puntos_int += 1
                    break
                case "c":
                    print("C) INCORRECTA. Porque no es la norma que regula las relaciones laborales.")
                    break
                case _:
                    print("Opción no válida. Introduce A, B o C.")
    
    #PREGUNTA 3
    while True:
            print("3. ¿Qué es un convenio colectivo?")
            print(" A) Un acuerdo entre representantes de trabajadores y empresarios para regular las condiciones laborales.")
            print(" B) Un documento que redacta exclusivamente el empresario.")
            print(" C) Un acuerdo que puede eliminar los derechos mínimos establecidos por la ley.")
    
            respuesta1_str = input("Seleccione una opción: ").strip().lower()
    
            match respuesta1_str:
                case "a":
                    print("A) CORRECTA. Porque regula las condiciones de trabajo, la productividad y la paz laboral.")
                    puntos_int += 1
                    break
                case "b":
                    print("B) INCORRECTA. Porque participan los representantes de los trabajadores y los empresarios.")
                    break
                case "c":
                    print("INCORRECTA. Porque debe respetar los mínimos establecidos por las normas superiores.")
                    break
                case _:
                    print("Opción no válida. Introduce A, B o C.")

    #PREGUNTA 4
    while True:
            print("4. ¿Qué organismo controla que se cumpla la normativa laboral?")
            print(" A) El SEPE.")
            print(" B) La Inspección de Trabajo y Seguridad Social.")
            print(" C) El Ayuntamiento.")
    
            respuesta1_str = input("Seleccione una opción: ").strip().lower()
    
            match respuesta1_str:
                case "a":
                    print("INCORRECTA. Porque el SEPE se ocupa de servicios y prestaciones relacionados con el empleo.")
                    break
                case "b":
                    print("CORRECTA. Porque controla el cumplimiento de la normativa laboral, de Seguridad Social y de prevención de riesgos.")
                    puntos_int += 1
                    break
                case "c":
                    print("C) INCORRECTA. Porque no es el organismo encargado de esa función.")
                    break
                case _:
                    print("Opción no válida. Introduce A, B o C.")
    
    #PREGUNTA 5
    while True:
            print("5. ¿Qué es el derecho a la ocupación efectiva?")
            print(" A) Tener derecho a no acudir al trabajo.")
            print(" B) Poder elegir libremente el salario.")
            print(" C) Tener tareas y funciones específicas y los medios para desarrollarlas.")
    
            respuesta1_str = input("Seleccione una opción: ").strip().lower()
    
            match respuesta1_str:
                case "a":
                    print("A) INCORRECTA. Porque no significa tener derecho a faltar al trabajo.")
                    break
                case "b":
                    print("B) INCORRECTA. Porque no se refiere a la negociación salarial.")
                    break
                case "c":
                    print("C) CORRECTA. Porque el trabajador debe disponer de funciones y medios para realizar su trabajo.")
                    puntos_int += 1
                    break
                case _:
                    print("Opción no válida. Introduce A, B o C.")

    print("\n===== RESULTADO FINAL =====")
    print("Puntuación obtenida:", puntos_int)

    return


def main():
    while True:
        print()
        print("===== JUEGO EMPLEABILIDAD =====")
        print("1) Verdadero/Falso")
        print("2) Tipo test")
        print("0) Cerrar el programa")
        print()

        opcion_str = input("Selecciona una opción: ").strip()

        try:
            opcion_int = int(opcion_str)

        except ValueError:
            print("ERROR. Debe ser un número.")
            continue

        match opcion_int:
            case 1:
                fn_verdadero_falso()
            case 2:
                fn_tipo_test()
            case 0:
                print("Cerrando juego...")
                break
            case _:
                print("ERROR. Seleccione una opcion valida.")

main()