print("*** Operadores de asignacion ***")

numero = 5
print (f"El valor del numero : {numero}")

numero = 10
print(f'El valor del numero : {numero}')

cadena = "Saludos desde Python"
print(f'El valor del cadena : {cadena}')

# *** Asignacion multiple ***

x,y,z = 5, "Hola",9.15
print(f'El valor del x : {x}, y : {y}, z : {z}')

# *** Asignacion encadenada ***

a = b = c = 10
print(f'El valor del a : {a}, b {b}, c : {c}')

# Intercambio de valores de una varable sin utilizar variables temporales
x, y = 5, 10
print(f'valores iniciales x : {x}, y : {y}')
# Aplicando el concepto de asignacion multiple, intercambio valores
x, y = y,x
print(f'El valor invertidos x : {x}, y : {y}')

# Recibir multiples valores de la entrada del usuario
nombre, apellido = input("Ingrese el nombre y apellido separado por coma: ").split(",")
print(f"nombre: {nombre.strip()}, apellido: {apellido.strip()}")