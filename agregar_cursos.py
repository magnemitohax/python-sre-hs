import datos


def agregar_curso():
    print("\nAgregar curso")

    while True:
        codigo = input("Ingrese código del curso (solo números): ")

        if not codigo.isdigit():
            print("Ingrese solo números.")
            continue

        codigo = int(codigo)

        if codigo in datos.cursos:
            print("Ese código ya está asignado a otro curso.")
        else:
            break

    while True:
        nombre = input("Ingrese nombre del curso: ").strip().capitalize()

        if nombre != "":
            break
        else:
            print("Debe ingresar el nombre del curso.")

    while True:
        cupos = input("Ingrese la cantidad de cupos: ")

        if not cupos.isdigit():
            print("Ingrese solamente números.")
            continue

        cupos = int(cupos)

        if cupos > 0:
            break
        else:
            print("Se debe asignar al menos un cupo al curso.")

    datos.cursos[codigo] = (nombre, cupos, cupos)
    print("Curso agregado correctamente.")


def eliminar_curso():
    print("\nEliminar curso")

    if len(datos.cursos) == 0:
        print("No hay cursos registrados.")
        return

    for codigo, curso in datos.cursos.items():
        nombre, cupos_totales, cupos_disponibles = curso
        print(f"{codigo}.- {nombre} | Cupos disponibles: {cupos_disponibles}/{cupos_totales}")

    codigo = input("\nIngrese el código del curso a eliminar (o '0' para cancelar): ")

    if codigo == "0":
        print("Operación cancelada.")
        return

    if not codigo.isdigit():
        print("Debe ingresar solo números.")
        return

    codigo = int(codigo)

    if codigo in datos.cursos:
        nombre = datos.cursos[codigo][0]
        del datos.cursos[codigo]
        print(f"Curso '{nombre}' eliminado correctamente.")
    else:
        print("Curso no encontrado.")


def menu():
    while True:
        print("\nMenú de cursos")
        print("1. Agregar curso")
        print("2. Eliminar curso")
        print("3. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_curso()
        elif opcion == "2":
            eliminar_curso()
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")
