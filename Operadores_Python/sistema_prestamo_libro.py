from operador_and import resultado

print("*** SISTEMA DE PRESTAMO ***")

DISTANCIA_PERMITIDA_KM = 3
credencial = (input("Tienes credencial de estudiante si - no: "))
distancia_biblioteca_km = int(input("A cuantos Km vives de la biblioteca: "))

es_legible_prestamo = credencial.strip().lower() == "si" or distancia_biblioteca_km <= DISTANCIA_PERMITIDA_KM
print(f"Eres legible para prestamo? {es_legible_prestamo}")