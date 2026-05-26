#Entrada datos

nombre = input("Ingresa tu nombre: ")
print(f"Ingresa tu nombre: {nombre}")

#Cuidado con la conversion de tipos al trabajar con valores numericos
#Forma correcta: envolver con int() o float()
#Recordar que cuando se pide con input devuleve una cadena por eso se debe tranformar el dato con int o float segun corresponda

edad = int(input("Ingresa tu edad: "))
print(f"Tu edad es de: {edad}")
print(edad + 5 )


#Para decimales (precio, altura)

precio = int(input("Ingresa tu precio: "))
print(f"Tu precio es de: {precio}")
altura = float(input("Ingresa tu altura: "))
print(f"Tu altura es de: {altura}")