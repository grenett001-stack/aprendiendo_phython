print("*** Sistema de estacion del año")

# CONSTANTES PARA DETERMINAR LAS ESTACIONES DEL AÑO.

VERANO = 1, 2, 3
PRIMAVERA =  4, 5
INVIERNO = 6, 7, 8
OTOÑO = [9, 10, 11]

# SOLICITAR MES DEL AÑO AL USUARIO.

mes_del_año = int(input("Ingresa el mes del  año (1-12): "))

# TRABAJAR CON LOS DATOS PARA ENTREGAR LOS RESULTADOS

if mes_del_año in VERANO:
    print("El mes que elegiste corresponde a Verano")
elif mes_del_año in PRIMAVERA:
    print("El mes que elegiste corresponde a primavera")
elif mes_del_año in INVIERNO:
    print("el mes que elegiste corresponde a invierno")
elif mes_del_año in OTOÑO:
    print("El mes que elegiste corresponde a otoño")
else:
    print("La estacion ingresada no existe")
