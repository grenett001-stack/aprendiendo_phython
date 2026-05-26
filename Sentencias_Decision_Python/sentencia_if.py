print(f"*** Sentencia if ***")

edad = int(input("Ingresa tu edad: "))

#edad = 10
if edad >= 18:
    print(f"El es mayor de edad tienes {edad}")
elif edad >= 14:
    print(f"El es menor de edad tienes {edad}")
else:
    print(f"eres un niño ,  tienes {edad}")