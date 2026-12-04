cantidadCotizaciones = 0
while cantidadCotizaciones <= 0:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
        if cantidadCotizaciones <= 0:
            print("¡Error! Ingrese un número entero positivo.")
    except:
        print("¡Error! Ingrese un número entero positivo.")

contadorVip = 0
contadorRegular = 0
montoTotalCotizado = 0

for numeroCotizacion in range(1, cantidadCotizaciones + 1):
    print("--- Cotización " + str(numeroCotizacion) + " ---")

    codigoSocio = input("Ingrese código del socio: ")
    cantidadEspacios = 0
    cantidadNumeros = 0
    for caracter in codigoSocio:
        if caracter == " ":
            cantidadEspacios += 1
        if caracter.isdigit():
            cantidadNumeros += 1
    while len(codigoSocio) < 6 or cantidadEspacios > 0 or cantidadNumeros == 0:
        print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
        codigoSocio = input("Ingrese código del socio: ")
        cantidadEspacios = 0
        cantidadNumeros = 0
        for caracter in codigoSocio:
            if caracter == " ":
                cantidadEspacios += 1
            if caracter.isdigit():
                cantidadNumeros += 1

    plan = input("Ingrese plan (A, B o C): ").upper()
    while plan != "A" and plan != "B" and plan != "C":
        print("¡Plan inválido! Ingrese A, B o C.")
        plan = input("Ingrese plan (A, B o C): ").upper()

    mesesContratados = 0
    while mesesContratados < 1 or mesesContratados > 12:
        try:
            mesesContratados = int(input("Ingrese meses a contratar (1 a 12): "))
            if mesesContratados < 1 or mesesContratados > 12:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except:
            mesesContratados = 0
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    if plan == "A":
        valorMensual = 40000
    elif plan == "B":
        valorMensual = 32000
    else:
        valorMensual = 25000

    subtotal = valorMensual * mesesContratados

    if mesesContratados >= 6:
        if plan == "C":
            porcentajeDescuento = 12
        else:
            porcentajeDescuento = 20
    elif mesesContratados >= 3:
        if plan == "C":
            porcentajeDescuento = 5
        else:
            porcentajeDescuento = 10
    else:
        porcentajeDescuento = 0

    descuento = subtotal * porcentajeDescuento // 100

    if plan == "A":
        matricula = 0
    else:
        matricula = 10000

    totalPagar = subtotal - descuento + matricula
    montoTotalCotizado += totalPagar

    if totalPagar >= 150000:
        contadorVip += 1
        print("Total a pagar: $" + str(totalPagar) + " - Socio VIP")
    else:
        contadorRegular += 1
        print("Total a pagar: $" + str(totalPagar) + " - Socio Regular")

print("=== RESUMEN DE COTIZACIONES ===")
print("Socios VIP: " + str(contadorVip))
print("Socios regulares: " + str(contadorRegular))
print("Monto total cotizado: $" + str(montoTotalCotizado))