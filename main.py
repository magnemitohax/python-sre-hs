import registro_usuario
import login
import agregar_cursos
import inscribir_alumno
import mostrar_cursos
import mostrar_resumen


def menu_inicial():
    """Menú de acceso: permite iniciar sesión o registrar un usuario nuevo."""
    while True:
        print("\nSistema de Registro Estudiantil HumanShift")
        print("1. Iniciar sesión")
        print("2. Registrar usuario")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            return login.iniciar_sesion()
        elif opcion == "2":
            registro_usuario.registrar_usuario()
        elif opcion == "3":
            return False
        else:
            print("Opción no válida.")


def menu_principal():
    """Menú principal del sistema, disponible tras iniciar sesión."""
    while True:
        print("\nSistema de Registro Estudiantil HumanShift")
        print("1. Agregar o eliminar cursos")
        print("2. Inscribir estudiante")
        print("3. Mostrar cursos disponibles")
        print("4. Mostrar resumen general")
        print("5. Salir del sistema")

        opcion = input("Seleccione una opción para continuar: ")

        if opcion == "1":
            agregar_cursos.menu()
        elif opcion == "2":
            inscribir_alumno.menu()
        elif opcion == "3":
            mostrar_cursos.menu()
        elif opcion == "4":
            mostrar_resumen.menu()
        elif opcion == "5":
            print("Cerrando programa.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__": #Evita el ingreso al menú principal sin pasar por el login. Se debe pasar por el login si o si, independiente si es usuario registrado o usuario nuevo.
    if menu_inicial():
        menu_principal()
    else:
        print("\nAcceso denegado. Programa finalizado.")
