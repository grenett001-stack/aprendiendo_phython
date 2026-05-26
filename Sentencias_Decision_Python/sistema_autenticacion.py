print("*** Sistema de auteticacion ***")

# DECLARANDO LAS CONSTANTES PARA CONTRASEÑA Y USUARIO

USUARIO = "hmorales"
CONTRASEÑA = 123

# USUARIO DEBE INGRESAR EL USUARIO Y CONTRASEÑA VALIDAS

usuario = input("Ingrese su usuario: ")
contraseña = int(input("Ingresa tu contraseña "))

# VALIDANDO COMPARANDO LOS DATOS INGRESADOS POR EL USIARIO

if usuario == USUARIO and contraseña == CONTRASEÑA:
    print(f"Bienvenido al sistema: ", usuario)
elif usuario != USUARIO and contraseña == CONTRASEÑA:
    print("El usuario invalido")
elif contraseña != CONTRASEÑA and usuario == USUARIO:
    print("Contraseña invalida")
else:
    print("El usuario y la clave son invalidas")
