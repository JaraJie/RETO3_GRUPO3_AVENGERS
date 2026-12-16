import os

def fn_limpiar_pantalla():
    """Limpia la pantalla de la consola.
    """
    os.system("cls" if os.name == "nt" else "clear")


def fn_verdadero_falso():
    """Ejecuta el cuestionario de verdadero o falso.

    15 preguntas relacionadas con la empleabilidad
    y permite al usuario responder verdadero (v) o falso (f).

    Cada respuesta correcta suma 1 punto, mientras que las
    respuestas incorrectas restan 0,5.

    Al finalizar, muestra la puntuación total obtenida.
    """
    fn_limpiar_pantalla()
    print("\n===== VERDADERO O FALSO =====\n")
    print("INSTRUCCIONES:")
    print("Lee atentamente cada enunciado.")
    print("Selecciona Verdadero (v) o Falso (f).")
    print("Por cada respuesta correcta conseguirás 1 punto.")
    print("Las respuestas incorrectas restarán 0.5 puntos.")
    print("Al finalizar, podrás ver tu puntuación total.")
    print()
    print("¡Mucha suerte!")

    puntos_int = 0
    incorrectos_int = 0

    ## V/F 1
    while True:
        print("\n1. En una relación laboral, el empresario organiza y dirige la actividad del trabajador")

        respuesta1_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta1_str:
            case "v":
                print("Verdadero) Correcto. La relación laboral es dependiente: el empresario organiza y dirige el trabajo.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto. Esa dirección por parte del empresario es una de las características de la relación laboral.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 2
    while True:
        print("\n2. En el trabajo por cuenta ajena, los resultados del trabajo pertenecen al trabajador que los realiza.")

        respuesta2_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta2_str:
            case "v":
                print("Verdadero) Incorrecto. En el trabajo por cuenta ajena, los frutos del trabajo pertenecen al empresario desde que se producen.")
                incorrectos_int += 1
                break
            case "f":
                print("Falso) Correcto. El trabajador presta sus servicios para otra persona, que recibe los resultados.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 3
    while True:
        print("\n3. Un convenio colectivo puede empeorar los mínimos que establece el Estatuto de los Trabajadores")

        respuesta3_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta3_str:
            case "v":
                print("Verdadero) Incorrecto. El documento indica que el convenio puede mejorar las condiciones del Estatuto, pero no empeorarlas.")
                incorrectos_int += 1
                break
            case "f":
                print("Falso) Correcto. Debe respetar los mínimos establecidos por las normas de rango superior.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 4
    while True:
        print("\n4. La jornada ordinaria máxima es de 40 horas semanales de promedio en cómputo anual.")

        respuesta4_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta4_str:
            case "v":
                print("Verdadero) Correcto. Así figura en el material sobre la jornada de trabajo.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto. El documento establece ese máximo como promedio anual.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 5
    while True:
        print("\n5. Las vacaciones anuales mínimas son de 30 días naturales y, por regla general, no se pueden cambiar por dinero.")

        respuesta5_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta5_str:
            case "v":
                print("Verdadero) Correcto. El material fija ese mínimo y señala que solo se compensan con dinero si termina la relación laboral sin haberlas disfrutado.")
                puntos_int += 1
                break
            case "f":
                print("Falso) INCORRECTA. [Razon].Falso) Incorrecto. La regla general es disfrutarlas, no sustituirlas por un pago.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 6
    while True:
        print("\n¿6. El salario en especie puede superar el 30% del salario total?")

        respuesta6_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta6_str:
            case "v":
                print("Verdadero) Incorrecto. El salario en especie no puede superar el 30% del salario total.")
                incorrectos_int += 1
                break
            case "f":
                print("Falso) Correcto. El salario en especie tiene un límite máximo del 30% del salario total.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 7
    while True:
        print("\n7. El salario neto se obtiene restando las deducciones al total devengado o salario bruto")

        respuesta7_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta7_str:
            case "v":
                print("Verdadero) Correcto. La nómina calcula el líquido a percibir restando el total a deducir del total devengado.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto. Las deducciones sí se restan para obtener el salario neto.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 8
    while True:
        print("\n8. La base de cotización por contingencias profesionales se calcula sumando las horas extraordinarias a la base por contingencias comunes")

        respuesta8_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta8_str:
            case "v":
                print("Verdadero) Correcto. El material presenta la fórmula BCCP = BCCC + horas extraordinarias.")
                puntos_int += 1
                break
            case "f":
                incorrectos_int += 1
                print("Falso) Incorrecto. Esa suma sí forma parte del cálculo indicado para la base por contingencias profesionales.")
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 9
    while True:
        print("\n9. La aportación del trabajador a la Seguridad Social se descuenta en la nómina")

        respuesta9_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta9_str:
            case "v":
                print("Verdadero) Correcto. Las aportaciones del trabajador aparecen entre las deducciones de la nómina.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto. El documento las incluye en el apartado de deducciones.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 10
    while True:
        print("\n10. El IPREM se utiliza como índice de referencia para determinar algunas prestaciones, beneficios o servicios públicos")

        respuesta10_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta10_str:
            case "v":
                print("Verdadero) Correcto. Esa es la función que describe el material para el IPREM.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto. El documento sí lo presenta como referencia para algunas prestaciones, beneficios y servicios.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).") 

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 11
    while True:
        print("\n11.La empresa debe entregar un recibo individual que justifique el pago del salario")

        respuesta11_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta11_str:
            case "v":
                print("Verdadero) Correcto. El documento indica que, al liquidar y pagar el salario, la empresa debe entregar un recibo individual.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto. El recibo justificativo es obligatorio, aunque puede usarse otro modelo acordado que detalle claramente percepciones y deducciones.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).") 
    
    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
     ## V/F 12
    while True:
        print("\n12.El salario mínimo interprofesional lo fija anualmente el Gobierno")

        respuesta12_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta12_str:
            case "v":
                print("Verdadero) Correcto. Así lo explica el material sobre el SMI.")
                puntos_int += 1
                break
            case "f":
                print("Falso) Incorrecto.  El documento atribuye al Gobierno la fijación anual del SMI. .")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).") 

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
     ## V/F 13
    while True:
        print("\n13.El empresario puede sancionar a un trabajador quitándole las vacaciones")

        respuesta13_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta13_str:
            case "v":
                print("Verdadero) Incorrecto. Las sanciones no pueden suprimir periodos de descanso, incluidas las vacaciones.")
                incorrectos_int += 1
                break
            case "f":
                print("Falso) Correcto. El empresario no puede sancionar a un trabajador quitándole las vacaciones.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 14
    while True:
        print("\n14.Las horas extraordinarias son siempre obligatorias para el trabajador.")

        respuesta14_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta14_str:
            case "v":
                print("Verdadero) Incorrecto. Por regla general, las horas extraordinarias son voluntarias, salvo determinadas excepciones.")
                incorrectos_int += 1
                break
            case "f":
                print("Falso) Correcto. Las horas extraordinarias no son siempre obligatorias.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).") 

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    ## V/F 15
    while True:
        print("\n15.El IPREM se usa como referencia para algunas prestaciones, beneficios o servicios públicos")

        respuesta15_str = input("\nSeleccione una opción (v/f): ").strip().lower()

        match respuesta15_str:
            case "v":
                print("Verdadero) Correcto. El material lo define como un índice de referencia para esos fines.")
                puntos_int += 1   
                break
            case "f":
                print("Falso) Incorrecto. Esa función sí aparece descrita en el documento.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce Verdadero (v) o Falso (f).")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()
    puntuacion_final_flt = puntos_int - incorrectos_int * 0.5
    print("\n===== RESULTADO FINAL =====")

    
    if puntuacion_final_flt <= 0:
        print("Puntuación obtenida: 0")
        print("Revisa los temarios!!!")
        return
    print("Aciertos:", puntos_int)
    print("Fallos:", incorrectos_int)
    print("Puntuación Final:",  puntuacion_final_flt,"/ 15")

    
    input("\nPulse una tecla para volver al menú.")
    fn_limpiar_pantalla()
    return


def fn_tipo_test():
    """Ejecuta un cuestionario de tipo test.

    15 preguntas con tres opciones de respuesta
    (A, B o C) relacionadas con la empleabilidad.

    Cada respuesta correcta suma 1 punto y cada respuesta
    incorrecta penaliza con 0.33 puntos.

    Al finalizar, calcula y muestra la puntuación obtenida
    sobre 15 puntos y su equivalencia sobre 10.
    """
    print("\n===== TIPO TEST =====\n")

    print("INSTRUCCIONES:")
    print("Lee atentamente cada pregunta.")
    print("Selecciona A, B o C.")
    print("Por cada respuesta correcta conseguirás 1 punto.")
    print("Las respuestas incorrectas penalizarán con un -0.33 puntos.")
    print("Al finalizar, podrás ver tu puntuación total.")
    print()
    print("¡Mucha suerte!")

    puntos_int = 0
    incorrectos_int = 0

    #PREGUNTA 1
    while True:
        print("\n1. ¿Cuáles son las cinco características de una relación laboral ordinaria?")
        print(" A) Voluntaria, por cuenta ajena, remunerada, personalísima y dependiente.")
        print(" B) Obligatoria, autónoma, gratuita, personal y dependiente.")
        print(" C) Voluntaria, por cuenta propia, remunerada, colectiva e independiente.")

        respuesta1_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta1_str:
            case "a":
                print("A) CORRECTA. Porque reúne las cinco características que establece el Estatuto de los Trabajadores.")
                puntos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque el trabajo no es obligatorio ni gratuito y no es autónomo.")
                incorrectos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque la relación laboral es por cuenta ajena, personalísima y dependiente.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 2
    while True:
        print("\n2. ¿Cuál es la norma básica del Derecho laboral?")
        print(" A) El Código Civil.")
        print(" B) El Estatuto de los Trabajadores.")
        print(" C) La Ley de Seguridad Ciudadana.")

        respuesta2_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta2_str:
            case "a":
                print("A) INCORRECTA. Porque regula principalmente las relaciones civiles y no es la norma básica laboral.")
                incorrectos_int += 1
                break
            case "b":
                print("B) CORRECTA. Porque el Estatuto de los Trabajadores regula las condiciones de trabajo.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque no es la norma que regula las relaciones laborales.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 3
    while True:
        print("\n3. ¿Qué es un convenio colectivo?")
        print(" A) Un acuerdo entre representantes de trabajadores y empresarios para regular las condiciones laborales.")
        print(" B) Un documento que redacta exclusivamente el empresario.")
        print(" C) Un acuerdo que puede eliminar los derechos mínimos establecidos por la ley.")

        respuesta3_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta3_str:
            case "a":
                print("A) CORRECTA. Porque regula las condiciones de trabajo, la productividad y la paz laboral.")
                puntos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque participan los representantes de los trabajadores y los empresarios.")
                incorrectos_int += 1
                break
            case "c":
                print("INCORRECTA. Porque debe respetar los mínimos establecidos por las normas superiores.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 4
    while True:
        print("\n4. ¿Qué organismo controla que se cumpla la normativa laboral?")
        print(" A) El SEPE.")
        print(" B) La Inspección de Trabajo y Seguridad Social.")
        print(" C) El Ayuntamiento.")

        respuesta4_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta4_str:
            case "a":
                print("INCORRECTA. Porque el SEPE se ocupa de servicios y prestaciones relacionados con el empleo.")
                incorrectos_int += 1
                break
            case "b":
                print("CORRECTA. Porque controla el cumplimiento de la normativa laboral, de Seguridad Social y de prevención de riesgos.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque no es el organismo encargado de esa función.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 5
    while True:
        print("\n5. ¿Qué es el derecho a la ocupación efectiva?")
        print(" A) Tener derecho a no acudir al trabajo.")
        print(" B) Poder elegir libremente el salario.")
        print(" C) Tener tareas y funciones específicas y los medios para desarrollarlas.")

        respuesta5_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta5_str:
            case "a":
                print("A) INCORRECTA. Porque no significa tener derecho a faltar al trabajo.")
                incorrectos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque no se refiere a la negociación salarial.")
                incorrectos_int += 1
                break
            case "c":
                print("C) CORRECTA. Porque el trabajador debe disponer de funciones y medios para realizar su trabajo.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 6
    while True:
        print("\n6. ¿Qué porcentaje máximo puede representar el salario en especie sobre el salario total?")
        print(" A) El 50 %.")
        print(" B) El 40 %.")
        print(" C) El 30 %.")

        respuesta6_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta6_str:
            case "a":
                print("A) INCORRECTA. Porque supera el límite establecido.")
                incorrectos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque tampoco es el porcentaje máximo permitido.")
                incorrectos_int += 1
                break
            case "c":
                print("C) CORRECTA. Porque el salario en especie no puede superar el 30 %. del salario total.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 7
    while True:
        print("\n7. ¿Qué interés de mora debe abonar el empresario por retrasarse en el pago del salario?")
        print(" A) El 5%. anual.")
        print(" B) El 10 %. anual.")
        print(" C) El 15 %. anual.")

        respuesta7_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta7_str:
            case "a":
                print("A) INCORRECTA. Porque el interés establecido en los apuntes es superior.")
                incorrectos_int += 1
                break
            case "b":
                print("B) CORRECTA. Porque la impuntualidad en el pago obliga a abonar un interés de mora del 10 %. anual de lo adeudado.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque el porcentaje establecido es del 10 %, no del 15 %.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 8
    while True:
        print("\n8. ¿Qué es el SMI?")
        print(" A) Una ayuda económica para desempleados.")
        print(" B) El salario que decide libremente cada empresa.")
        print(" C) La remuneración mínima para un trabajo a tiempo completo, fijada anualmente por el Gobierno.")

        respuesta8_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta8_str:
            case "a":
                print("A) INCORRECTA. Porque no es una prestación por desempleo.")
                incorrectos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque no lo decide libremente cada empresa.")
                incorrectos_int += 1
                break
            case "c":
                print("C) CORRECTA. Porque es el salario mínimo establecido anualmente por el Gobierno.")
                puntos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 9
    while True:
        print("\n9. ¿Qué función tiene el FOGASA?")
        print(" A) Garantizar determinados salarios e indemnizaciones pendientes cuando la empresa es insolvente o está en concurso.")
        print(" B) Gestionar las vacaciones de los trabajadores.")
        print(" C) Fijar el salario mínimo interprofesional.")

        respuesta9_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta9_str:
            case "a":
                print("A) CORRECTA. Porque el Fondo de Garantía Salarial protege el cobro de determinados salarios e indemnizaciones pendientes.")
                puntos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque no gestiona las vacaciones.")
                incorrectos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque el SMI lo fija el Gobierno.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 10
    while True:
        print("\n10. ¿Cómo se calcula el salario neto?")
        print(" A) Total devengado más total a deducir.")
        print(" B) Total devengado menos total a deducir.")
        print(" C) Total a deducir menos salario base.")

        respuesta10_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta10_str:
            case "a":
                print("A) INCORRECTA. Porque las deducciones no se suman, se restan.")
                incorrectos_int += 1
                break
            case "b":
                print("B) CORRECTA. Porque el salario neto es el salario bruto menos las deducciones.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque no utiliza el total devengado y no es la fórmula correcta.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 11
    while True:
        print("\n11. ¿Qué es un contrato de trabajo?")
        print(" A) Un acuerdo por el que el trabajador presta servicios voluntariamente a cambio de una remuneración y bajo la dirección del empresario.")
        print(" B) Un acuerdo por el que el trabajador presta servicios gratuitamente.")
        print(" C) Un acuerdo por el que el empresario trabaja bajo las órdenes del trabajador.")

        respuesta11_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta11_str:
            case "a":
                print("A) CORRECTA. Porque el trabajador presta servicios voluntariamente, recibe una remuneración y se somete a la organización y dirección empresarial.")
                puntos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque el trabajo debe ser remunerado.")
                incorrectos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque es el empresario quien organiza y dirige el trabajo.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 12
    while True:
        print("\n12. ¿En qué caso puede trabajar legalmente un menor de 16 años?")
        print(" A) En cualquier empresa con autorización de sus padres.")
        print(" B) En espectáculos públicos con permiso de la autoridad laboral y sin perjudicar su salud ni su formación.")
        print(" C) En cualquier trabajo a tiempo parcial.")

        respuesta12_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta12_str:
            case "a":
                print("A) INCORRECTA. Porque la autorización familiar no permite trabajar con carácter general a menores de 16 años.")
                incorrectos_int += 1
                break
            case "b":
                print("B) CORRECTA. Porque existe una excepción para actividades como teatro, televisión o circo, con autorización específica.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque trabajar a tiempo parcial no elimina la edad mínima legal.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 13
    while True:
        print("\n13. ¿Qué contratos pueden celebrarse verbalmente?")
        print(" A) El contrato fijo discontinuo y el contrato de sustitución.")
        print(" B) El contrato indefinido ordinario y el contrato por circunstancias de la producción a tiempo completo inferior a cuatro semanas.")
        print(" C) Todos los contratos temporales.")

        respuesta13_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta13_str:
            case "a":
                print("A) INCORRECTA. Porque estos contratos deben formalizarse por escrito.")
                incorrectos_int += 1
                break
            case "b":
                print("B) CORRECTA. Porque son las dos excepciones que aparecen en los apuntes a la obligación general de formalización escrita.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque no todos los contratos temporales pueden ser verbales.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 14
    while True:
        print("\n14. ¿En qué plazo debe el empresario comunicar el contrato a la oficina de empleo?")
        print(" A) 10 días hábiles.")
        print(" B) 15 días naturales.")
        print(" C) 30 días hábiles.")

        respuesta14_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta14_str:
            case "a":
                print("A) CORRECTA. Porque el empresario dispone de 10 días hábiles desde la celebración del contrato.")
                puntos_int += 1
                break
            case "b":
                print("B) INCORRECTA. Porque el plazo no es de 15 días naturales.")
                incorrectos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque el plazo es inferior a 30 días hábiles.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    input("\nPulsa Enter para continuar")
    fn_limpiar_pantalla()

    #PREGUNTA 15
    while True:
        print("\n15. ¿Qué sucede si un contrato contiene una cláusula abusiva o en fraude de ley?")
        print(" A) Se considera válida porque el trabajador ha firmado el contrato.")
        print(" B) Se considera como no puesta y no perjudica al trabajador.")
        print(" C) Se anula automáticamente todo el contrato.")

        respuesta15_str = input("\nSeleccione una opción: ").strip().lower()

        match respuesta15_str:
            case "a":
                print("A) INCORRECTA. Porque la firma del trabajador no convierte una cláusula abusiva en válida.")
                incorrectos_int += 1
                break
            case "b":
                print("B) CORRECTA. Porque la cláusula se considera como no puesta, sin que necesariamente se anule el contrato completo.")
                puntos_int += 1
                break
            case "c":
                print("C) INCORRECTA. Porque la consecuencia no es necesariamente la anulación de todo el contrato.")
                incorrectos_int += 1
                break
            case _:
                print("Opción no válida. Introduce A, B o C.")

    puntuacion_final_flt = puntos_int - incorrectos_int * 0.33

    print("\n===== RESULTADO FINAL =====")

    if puntuacion_final_flt <= 0:
        print("Puntuación obtenida: 0")
        print("Revisa los temarios!!!")
    else:
        print("Aciertos:", puntos_int)
        print("Fallos:", incorrectos_int)
        print("Puntuación (sobre 10):", round(puntuacion_final_flt/15*10,2))

    input("\nPulse una tecla para volver al menú.")


def main():
    """Gestiona el menú principal del juego.

    Muestra las opciones disponibles y permite al usuario
    seleccionar entre el cuestionario de verdadero o falso,
    el cuestionario de tipo test o cerrar el programa.

    Comprueba que la opción introducida sea válida y controla
    los errores cuando el usuario introduce un valor incorrecto.
    """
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
                fn_limpiar_pantalla()
            case 2:
                fn_tipo_test()
                fn_limpiar_pantalla()
            case 0:
                print("Cerrando juego...\n")
                break
            case _:
                print("ERROR. Seleccione una opcion valida.")

main()