import datos


def mostrar_resumen():
    print("\n--- Resumen general del sistema ---")
    print(f"Usuarios registrados: {len(datos.usuarios)}")
    print(f"Cursos registrados: {len(datos.cursos)}")

    total_cupos = sum(cupos_totales for _, cupos_totales, _ in datos.cursos.values())
    cupos_disponibles = sum(disponibles for _, _, disponibles in datos.cursos.values())

    print(f"Cupos totales ofrecidos: {total_cupos}")
    print(f"Cupos disponibles actualmente: {cupos_disponibles}")
    print(f"Alumnos distintos inscritos: {len(datos.alumnos)}")
    print(f"Total de inscripciones realizadas: {len(datos.inscripciones)}")


def menu():
    mostrar_resumen()
