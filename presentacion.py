
from config import ANCHO, RESTAURANTE, BIENVENIDA, SLOGAN, TITULO
from pagos import calcular_total


def mostrar_bienvenida():
    print("*" * ANCHO)
    print("*" * 2 + BIENVENIDA.center(ANCHO - 4) + "*"  * 2)
    print("*" * ANCHO)
    print("*" + SLOGAN.center(ANCHO - 2).title() + "*")
    print("*" * ANCHO)


def mostrar_menu(menu):
    print(" ")

    print("=" * ANCHO)
    print("|" + TITULO.center(ANCHO - 2) + "|")
    print("=" * ANCHO)

    print("|" + " ID ".center(5) + "Plato".center(51).upper() + "Precio".center(12).upper() + "|")
    print("-" * ANCHO)

    for i in range(len(menu)):

        plato = menu[i][0]
        precio = menu[i][1]

        print("|" + str(i + 1).center(5) + "|" + plato.center(49).title() + "|" + f"${precio}".center(12) + "|")

    print("=" * ANCHO)
    print(" ")


def mostrar_instrucciones(menu, domicilio):
    print(f"Para hacer tu pedido en {RESTAURANTE} \ndebes ingresar cuantos pedidos \ny debes ingresar el ID del plato ")
    print(" ")
    print(f"Debes seleccionar antre 1 - {len(menu)}  o E para salir")
    print(" ")
    print("El domicilio tiene un costo de 5000")

    print(" ")
    print("=" * ANCHO)
    print(" ")


def resumen(menu, cantidades, domicilio):
    print("=" * ANCHO)
    print("RESUMEN DEL PEDIDO".center(ANCHO))
    print("=" * ANCHO)

    total_productos = 0

    for i in range(len(menu)):
        if cantidades[i] > 0:
            subtotal = menu[i][1] * cantidades[i]

            print(f"{menu[i][0].title()}   x   {cantidades[i]}   =   ${subtotal:,}".replace(",", "."))

            total_productos += subtotal

    print("-" * ANCHO)

    print(f"SUBTOTAL: ${total_productos:,}".replace(",", "."))
    if total_productos > 0:

        print(f"\nDOMICILIO: ${domicilio}\nTOTAL: ${calcular_total(menu, cantidades, domicilio)}")


def mostrar_cierre(nombre):
    DESPEDIDA = f"vuelve pronto {nombre} es un gusto atenderte"

    print("")
    print(f"Gracias {nombre} por comprar en {RESTAURANTE}.\nApoyas a agricultores locales")
    print("Registro de pedidos finalizado.\n".center(ANCHO))

    print("=" * ANCHO)
    print(" ")

    print("*" * ANCHO)
    print("*" * 2 + RESTAURANTE.center(ANCHO - 4) + "*"  * 2)
    print("*" * ANCHO)
    print("*" * 2 + DESPEDIDA.center(ANCHO - 4).title() + "*"  * 2)
    print("*" * ANCHO)
    print("*" + SLOGAN.center(ANCHO - 2).title() + "*")
    print("*" * ANCHO)
