print(f"Aplicacion de salud y Fitness ***")

# SOLICITANDO LA INFORMACION AL USUARIO.
nombre_usuario = input("ingrese su nombre de usuario: ")
pasos_al_dia = int(input("ingrese la cantidad de pasos del dia : "))

# DEFINIENDO LAS CONSTANTES.
META_PASOS_DIARIO = 10000
CALORIAS_POR_PASO = 0.04

# SACAR CALCULOS.
calorias_quemadas = pasos_al_dia * CALORIAS_POR_PASO
meta_cumplida_txt = "si"  if pasos_al_dia >= META_PASOS_DIARIO else "no"

# MOSTRAMOS INFORMACION
print("Ël nombre del usuario es: ", nombre_usuario)
print(f"Las calorias quemadas por el dia fueron de: {calorias_quemadas:.0f}")
print(f"La meta fue alcanzada {meta_cumplida_txt} {pasos_al_dia}")
print(f"Los pasos que realizaste en el dia fueron de: {pasos_al_dia:.0f}")
