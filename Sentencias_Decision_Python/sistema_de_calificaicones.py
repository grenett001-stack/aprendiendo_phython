print("*** Sistema de calificaciones ***")

# SOLICITAR NOTA AL USUARIO.

nota = int(input("Ingresa tu nota:1-10 "))

#TRABAJAR CON LA NOTA PARA ENCONTRAR EL RESULTADO.

if nota >= 9 and nota <= 10:
    print("La nota que obtuviste fue una A")
elif nota >= 8 and nota < 9:
    print("La nota que obtuviste fue una B")
elif nota >= 7 and nota < 8:
    print("La nota que obtuviste fue una C")
elif nota >= 6 and nota < 7:
    print("La nota que obtuviste fue una F")
else:
    print("Valor desconocido")



