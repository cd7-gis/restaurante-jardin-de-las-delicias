
def calcular_total(menu, cantidades, domicilio):
    total = 0

    for i in range(len(menu)):

        precio = menu[i][1]
        cantidad = cantidades[i]

        subtotal = precio * cantidad
        total += subtotal

    if sum(cantidades) > 0:
        total += domicilio
    return total


def calculadora_efectivo(total):
    while True:
        try:
            efectivo = int(input("Ingresa el valor con el que pagas:  "))
            print("")

            if efectivo < total:
                faltante = total - efectivo
                print(f"Monto insuficiente. Te faltan ${faltante:,}".replace(",", "."))
                print("")
                continue

            cambio = efectivo - total
            return cambio

        except ValueError:
            print("Ingresa un número entero válido.")
