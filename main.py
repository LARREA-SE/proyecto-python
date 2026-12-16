
# main.py - Punto de entrada del sistema

print("=== SEMAFA - Sistema de Gestion de Software ===")
print("Version 1.0 - Inicializada correctamente")


def mostrar_menu():
    print("\n=== MENU PRINCIPAL ===")
    print("1. Iniciar Sesion")
    print("2. Registrar Usuario")
    print("3. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        import login
        login.solicitar_login()

    elif opcion == "2":
        print("Opcion de registro seleccionada")

    elif opcion == "3":
        print("Saliendo del sistema...")

    else:
        print("Opcion no valida")


if __name__ == "__main__":
    mostrar_menu()
