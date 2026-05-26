print("*** Sistema para generar mail ***")

# Solicitar datos al usuario
nombre_mail = input("Ingresa tus nombres: " )
apellidos_mail = input("Ingresa tus apellidos: ")
empresa_mail = input("Ingresa nombre de empresa: ")
extension_mail = input("Ingresa extension de dominio: ")

#Normalizar datos recibidos
nombre_mail = nombre_mail.strip().replace(" ", ".").lower()
apellidos_mail = apellidos_mail.replace(" ", ".").lower()
empresa_mail = empresa_mail.replace(" ", ".").lower()
extension_mail = extension_mail.replace(" ", ".").lower()


mail_nuevo = f"{nombre_mail}.{apellidos_mail}@{empresa_mail}.{extension_mail}"

print(f"Tu mail nuevo es:\n {mail_nuevo}")


