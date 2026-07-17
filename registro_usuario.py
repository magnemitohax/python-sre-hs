import getpass
import datos


def registrar_usuario():
    print("\nRegistro de usuario")

    while True:
        usuario = input("Ingrese nombre de usuario (o '0' para cancelar): ")

        if usuario == "0":
            print("Registro cancelado.")
            return

        if usuario == "":
            print("El nombre de usuario no puede estar vacío.")
            continue

        if usuario in datos.usuarios:
            print("Ese nombre de usuario ya existe.")
            continue

        break

    while True:
        contraseña = getpass.getpass("Ingrese una contraseña: ")
        confirmar = getpass.getpass("Confirme la contraseña: ") #----> Getpass evita que la contraseña sea vista por un tercero. 

        if contraseña == "":
            print("La contraseña no puede estar vacía.")
        elif contraseña != confirmar:
            print("Las contraseñas no coinciden. Intente nuevamente.")
        else:
            break

    datos.usuarios[usuario] = contraseña
    print(f"Usuario '{usuario}' registrado correctamente.")


def menu():
    while True:
        print("\nMenú de usuarios")
        print("1. Registrar nuevo usuario")
        print("2. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            break
        else:
            print("Opción no válida.")
