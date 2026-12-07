
from config import ANCHO, RESTAURANTE
from datos import menu, domicilio

from pedidos import (
    pedir_nombre,
    pedir_cantidad_platos,
    registrar_pedido
)

from pagos import (
    calcular_total,
    calculadora_efectivo
)

from presentacion import (
    mostrar_bienvenida,
    mostrar_menu,
    mostrar_instrucciones,
    resumen,
    mostrar_cierre
)


def main():

    cantidades = [0] * len(menu)

    mostrar_bienvenida()
    mostrar_menu(menu)
    mostrar_instrucciones(menu, domicilio)

    nombre = pedir_nombre()
    DESPEDIDA = f"vuelve pronto {nombre} es un gusto atenderte"

    print(" ")

    numero_orden = pedir_cantidad_platos(nombre)

    print(" ")
    print("-" * ANCHO)

    registrar_pedido(menu, cantidades, numero_orden)

    print("=" * ANCHO)
    print("")

    print(f" ¡Ñami! ¡Ñami! ".center(ANCHO))
    print(f"{nombre} \nEn {RESTAURANTE} es un placer cumplir tus antojos")

    resumen(menu, cantidades, domicilio)

    

    total = calcular_total(menu, cantidades, domicilio)


    if total > 0:

        print("=" * ANCHO)
        
        print("método de pago".center(ANCHO).upper())
        
        print("=" * ANCHO)

        pago = int(input("Escoje metodo de pago: 1. Efectivo o 2. Transferencia: -->"))
        print("")

        if pago == 1:
            cambio = calculadora_efectivo(total)
            print(f"Tu cambio es: ${cambio:,}".replace(",", "."))

        elif pago == 2:
            print("Has seleccionado transferencia.")

        else:
            print("Método de pago inválido.")

    else:
        print("No se realizó ningún pedido. No hay total a pagar.")

    print("")
    print("=" * ANCHO)
    print("")

    mostrar_cierre(nombre)


if __name__ == "__main__":
    main()
