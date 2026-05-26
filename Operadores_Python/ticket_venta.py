print("*** Generacion Ticket de Venta ***")

precio_leche = float(input("Precio de la leche: "))
precio_pan = float(input("Precio de la pan: "))
precio_lechuga = float(input("Precio de la lechuga: "))
precio_platano = float(input("Precio Platano: "))

# Calculo subtotal (sin incluir impuestos)
subtotal = precio_lechuga + precio_platano + precio_lechuga + precio_platano

#Calculo de descuento del 10%
descuento = subtotal * 0.10

# Calculo con impuesto 19%
costo_impuesto = subtotal * 0.19

# Costo total de la compra
costo_total = subtotal + costo_impuesto - descuento
print(f''''
Subtotal: ${subtotal:.2f}
Costo de descuento (10%): ${descuento:.2f}
Costo impuesto (19%): ${costo_impuesto:.2f}
Total compra: ${costo_total:.2f}
''')


