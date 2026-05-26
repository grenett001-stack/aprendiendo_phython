print("*** Sistema de reserva hotel ***")

# CONSTANTES DE LOS VALORES DE LOS CUARTOS CON Y SIN VISTA AL MAR

CUARTO_SIN_VISTA = 10.000
CUARTO_CON_VISTA = 20.000

# SOLICITAR LOS DATOS AL USUARIO

nombre_usuario = input("Nombre de usuario: ")
dias_en_hotel = int(input("Ingresa la cantidad de dias que te quedaras en el hotel: "))
vista_al_mar_txt = input("habitacion con vista al mar: (si - no) ")

# SACAR LOS CALCULOS DE LA ESTADIA

if vista_al_mar_txt.strip().lower() == "si":
    costo_total = CUARTO_CON_VISTA * dias_en_hotel
else:
    costo_total = CUARTO_SIN_VISTA * dias_en_hotel

# DETALLES DE LA RESERVACION A MOSTRAR
print("------------------------Detalle de la reservacion------------------")
print("Nombre de usuario: ", nombre_usuario)
print("Dias de la estadia: ", dias_en_hotel)
print(f"Escogiste una habitaicon con vista al mar: {vista_al_mar_txt}")
print(f"El costo toal de tu estadia es de {costo_total:.3f} ")
print(f"habitacion co vista al mar: {"Si" if vista_al_mar_txt else "No" }")
