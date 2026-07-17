import getpass
import datos


def iniciar_sesion():
    intentos = 3

    while intentos > 0:
        print("\nInicio de sesión sistema HS")

        usuario = input("Usuario: ")
        contraseña = getpass.getpass("Contraseña: ") #----> Getpass evita que la contraseña sea visible.

        if usuario in datos.usuarios and datos.usuarios[usuario] == contraseña:
            print(f"\nBienvenido/a {usuario}.")
            return True
        else:
            intentos -= 1
            if intentos > 0:
                print(f"Usuario y/o contraseña incorrectos. Quedan {intentos} intento(s).")
            else:
                print("\nSe han superado los intentos máximos. El programa se cerrará.")

    return False
