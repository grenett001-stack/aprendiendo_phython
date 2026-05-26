print("*** Valor dentro de rango ***")

VALOR_MINIMO = 0
VALOR_MAXIMO = 5


dato = int(input(f"Ingrese el valor {VALOR_MINIMO} {VALOR_MAXIMO}: "))

esta_dentro_rango =   dato >= VALOR_MINIMO and dato <= VALOR_MAXIMO
print(f" Valor dentro de rango?  {esta_dentro_rango} " )