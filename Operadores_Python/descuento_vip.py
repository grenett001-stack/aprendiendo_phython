print(f"*** Sistema de descueto VIP ***")

no_productos_descuento = 10
cantidad_productos = int(input("Cantidad de productos: "))
tiene_membresia = input("Tiene membresia?: ")

es_elegible_descuento = cantidad_productos >= no_productos_descuento and tiene_membresia.strip().lower() == "si"

print(f"Tiene acceso al descuento {es_elegible_descuento} ")

