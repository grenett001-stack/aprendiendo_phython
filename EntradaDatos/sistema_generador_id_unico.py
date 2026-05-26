from random import randint

print ("*** Sistema de generador ID unico ***")
import random
import random

nombre_id = (input(" Ingresa el nombre: "))
apellido_id = (input("Ingresa el apellido: "))
anio_nacimiento =  (input( "ingrese su año de nacimiento: YYYY"))
print(f"año de nacimiento: {anio_nacimiento}")

#Normalizar valores
nombre_primeras_dos = nombre_id.strip().upper()[0:2]
apellido_primeras_dos = apellido_id.strip().upper() [0:2] # se toma desde el indice
anio_nacimiento_ultimas_dos = anio_nacimiento.strip() [2:4]
print(anio_nacimiento)

#Generar el valor aletorio
numeros_aleatorios = randint(1000,9999)
print(numeros_aleatorios)

#Generar numero de ID unico
id_unico = f"{nombre_primeras_dos}{apellido_primeras_dos}{anio_nacimiento_ultimas_dos}{numeros_aleatorios}"

print(f"Tu numero de ID es : {id_unico}")

