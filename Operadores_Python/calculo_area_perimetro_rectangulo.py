print("*** Calculo de area y perimetro de un rectangulo ***")

altura = float(input(f"Ingresa la altura del rectangulo: "))
base = float(input(f"Ingresa la base del rectangulo: "))

#Calculo del area del rectangulo
area = base * altura
print(f"El area del rectangulo es: {area}")

#Calculo del perimetro del rectangulo
perimetro = 2 * (base + altura)
print(f"El perimetro del rectangulo es: {perimetro}")

