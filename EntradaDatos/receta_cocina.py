print("*** Recetas de Cocina***")

nombre_receta = input("Ingresa el nombre de la receta: ")
ingredientes = input("Ingresa los ingredientes: ")
tiempo_preparacion = int(input("Ingresa el tiempo de preparacion: ")) #(conversion de tiempo con el int)
dificultad_receta = (input("Ingresa el dificultad de receta: "))

print("------------------------------------------------")

print(f"Nombre de la receta es: {nombre_receta} ")
print(f"los ingredientes son: {ingredientes} " )
print(f"tiempo de preparacion es: {tiempo_preparacion} ")
print(f"Dificultad de receta es: {dificultad_receta}")