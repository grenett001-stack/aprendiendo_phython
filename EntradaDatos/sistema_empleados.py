# Sistema de empleados
print("*** sistema de empleados ***")

#Ingresos de datos por parte del usuario

nombre_empleado = input("Ingresa tu nombre: ")
Edad_empleado = int(input("Ingresa tu edad: "))
salario_empleado = float(input("Ingresa tu salario: "))

print(f"Los datos del empleado son: {nombre_empleado} : {Edad_empleado} : {salario_empleado}")

jefe_departamento = input("Ingresa si eres jefe de depto SI / NO: ")

jefe_departamento = jefe_departamento.lower() == "si"

#Imprimir los datos del empleado

print("\nDatos del empleado son: ")
print(f"Nombre del empleado : {nombre_empleado} ")
print(f"Edad del empleado : {Edad_empleado} ")
print(f"Salario del empleado : {salario_empleado:.2f} ")
print (f"Es jefe de departamento : {jefe_departamento} ")


