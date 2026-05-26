print("*** Bienvenido al sistema bancario ***")

salir_sistema_txt = input("Desea salir del sistema bancario? SI/NO: ")
salir_sistema = salir_sistema_txt.strip().lower() == "si"

if not salir_sistema:
    print("contiunamos dentro del sistema bancario")
else:
    print("Salimos del sistema bancario")