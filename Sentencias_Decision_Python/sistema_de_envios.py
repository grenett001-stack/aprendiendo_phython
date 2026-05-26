print("*** Sistema de Envios ***")

# DECLARANDO LAS CONSTANTES CON EL VALOR FIJO DE LOS COBROS POR ENVIO NACIONAL, INTERNACIONAL.

NACIONAL = 10
INTERNACIONAL = 20

# SOLICITANDO EL INGRESO DE LOS DATOS AL USUARIO, PESO Y DESTINO.

destino = input("Ingresa el  destino: Nacional o Internacional ")
peso = float(input("Ingresa el peso: KG "))

# destino_cobro = None  # VARIABLE PARA OCUPAR Y SACAR GUARDAR LOS CALCULOS DEL COBRO

# CALCULO DEL ENVIO DEL PAQUETE
costo_envio = None

if destino.strip().lower() == "nacional":
    costo_envio = NACIONAL * peso
elif destino.strip().lower() == "internacional":
    costo_envio = INTERNACIONAL * peso
else:
    print("El destino no existe, ingrese nuevamente")

# MOSTRAR POR PANTALLA EL COSTO DE ENVIO SOLO SI ES UN VALOR ES VALIDO

if costo_envio is not None:
    print(f"El destin que elegiste es : {destino}, y tiene un costo de {costo_envio}")
