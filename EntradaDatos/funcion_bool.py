#Programa funcion bool

#1. Numeros (int y float)
print(bool (0)) #False (vacio numerico)
print(bool (0.0)) #False
print(bool (42)) # True (existe valor)

#2. Texto (Strings)
#Cadena vacia = nada = False
print(bool (""))

#Cadena con espacio o texto = algo = True
print(bool (" ")) #True
print(bool ("Hola")) # True

# 3. None (Ausencia de valor)
vacio = None
print(bool(vacio)) # False

print(bool(False)) # False
print(bool(True ))