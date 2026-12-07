
from config import ANCHO, MAX_PLATOS


def pedir_nombre():
    while True:
        nombre = input("Ingresa tu nombre: ").title().strip()

        if 1 <= len(nombre) <= 12:
            return nombre

        print("Nombre inválido. Debe tener entre 1 y 12 caracteres.")


def pedir_cantidad_platos(nombre):
    while True:
        try:
            numero_orden = int(
                input(
                    f"{nombre} ¿Cuántos platos deseas ordenar? "
                    f"Entre 1 y {MAX_PLATOS}: "
                )
            )

            if 1 <= numero_orden <= MAX_PLATOS:
                print("")
                print("-" * ANCHO)
                return numero_orden

            print(f"Cantidad inválida. Puedes ordenar máximo {MAX_PLATOS} platos.")

        except ValueError:
            print("No es un número. Ingresa un número entero.")


def registrar_pedido(menu, cantidades, numero_orden):
    contador = 0

    while contador < numero_orden:

        pedido = input("Selecciona el ID de tu pedido o 'E' para salir: ")

        if pedido.lower() == "e":
            print("¡Ñami! ¡Ñami! Gracias por comprar...")
            break

        if not pedido.isdigit():
            print("Debes ingresar un número.")
            continue

        pedido = int(pedido)

        if pedido < 1 or pedido > len(menu):
            print("Selecciona una opción válida.")
            continue

        cantidades[pedido - 1] += 1
        contador += 1

        print(
            f"Tu pedido es el plato {menu[pedido - 1][0]} "
            f"\ny el precio es ${menu[pedido - 1][1]}\n"
        )
