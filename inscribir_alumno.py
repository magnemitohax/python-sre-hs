import datos


def inscribir_estudiante():
    if len(datos.cursos) == 0:
        print("\nNo hay cursos disponibles para inscripción.")
        return

    print("\n--- Cursos disponibles ---")
    for codigo, curso in datos.cursos.items():
        nombre, cupos_totales, cupos_disponibles = curso
        print(f"{codigo}.- {nombre} | Cupos disponibles: {cupos_disponibles}")

    asignatura = input("\nSeleccione un curso (o '0' para cancelar): ")

    if asignatura == "0":
        print("Operación cancelada.")
        return

    if not asignatura.isdigit():
        print("Debe ingresar solo números.")
        return

    asignatura = int(asignatura)

    if asignatura not in datos.cursos:
        print("Curso no encontrado.")
        return

    nombre_curso, cupos_totales, cupos_disponibles = datos.cursos[asignatura]

    if cupos_disponibles <= 0:
        print("No quedan cupos disponibles para ese curso.")
        return

    nombre_alumno = input("Ingrese el nombre del alumno: ").strip().capitalize()

    if nombre_alumno == "":
        print("Debe ingresar un nombre válido.")
        return

    datos.inscripciones.append((nombre_alumno, nombre_curso))
    datos.alumnos.add(nombre_alumno)
    datos.cursos[asignatura] = (nombre_curso, cupos_totales, cupos_disponibles - 1)

    print(f"El estudiante {nombre_alumno} quedó inscrito en {nombre_curso}.")


def ver_inscripciones():
    print("\nResumen de inscripciones")

    if len(datos.inscripciones) == 0:
        print("No se han hecho inscripciones.")
        return

    print(f"Cantidad de inscripciones: {len(datos.inscripciones)}")
    print("Lista de inscripciones:")
    for alumno, curso in datos.inscripciones:
        print(f"{alumno} - {curso}")

    print(f"\nCantidad de alumnos distintos inscritos: {len(datos.alumnos)}")
    print("Lista de alumnos registrados:")
    for alumno in datos.alumnos:
        print(f"{alumno}")


def menu():
    while True:
        print("\nMenú de inscripción")
        print("1. Inscribir estudiante")
        print("2. Ver inscripciones")
        print("3. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inscribir_estudiante()
        elif opcion == "2":
            ver_inscripciones()
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")
