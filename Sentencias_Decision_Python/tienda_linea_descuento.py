print("*** Sistema de Tienda en Linea ***")

MONTO_COMPRA_DESCUENTO = 1000 #Se declara una constante

# Solicitar datos de la compra al usuario
monto_compra = float(input("Ingresa el valor de la compra "))
es_miembro = input("Es miembro de  la tienda, Si/No? ")

descuento = 0 #Se crea una variable luego de solicitar los datos al cliente, usuario

# Condiciones para aplicar descuento segun lo detallado en el requerimiento
if monto_compra >= MONTO_COMPRA_DESCUENTO and es_miembro.strip().lower() == "si":
    descuento = 0.1  # Descuento del 10%

elif es_miembro.strip().lower() == "si":
    descuento = .05  # Descuento del 05%

elif monto_compra >= MONTO_COMPRA_DESCUENTO:
    descuento = .03  # Descuento del 03%

else:
    descuento = 0

    # Calculos para los descuentos
if descuento != 0:
    monto_descuento = monto_compra * descuento
    monto_final = monto_compra - monto_descuento

    print(f"\nFelicidades el monto de tu descuento es de: ${descuento * 100:.0f}%")
    print(f"El monto de tu compra es de: ${monto_compra:.2f}")
    print(f"El monto final de la compra con descuento: ${monto_final:.2f}")

else:

    print("\nNo obtuviste ningun tipo de descuento")
    print("Te invitamos hacerte miembro de la tienda")
    print(f"monto final de la compra: ${monto_compra:.2f}")
