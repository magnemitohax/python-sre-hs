import datos


def mostrar_cursos():
    if len(datos.cursos) == 0:
        print("\nNo hay cursos registrados.")
        return

    print("\nCatálogo de cursos")

    for codigo, curso in datos.cursos.items():
        nombre, cupos_totales, cupos_disponibles = curso

        print(f"Código: {codigo}")
        print(f"Curso: {nombre}")
        print(f"Cupos totales: {cupos_totales}")
        print(f"Cupos disponibles: {cupos_disponibles}")

        if cupos_disponibles > 0:
            print("Estado: Disponible")
        else:
            print("Estado: Sin cupos")

        print("-----------------------------")


def menu():
    mostrar_cursos()
