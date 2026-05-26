print("*** Casa de los espejos ***")

edad = int(input("Cual es tu edad? ?: "))
miedo_oscuridad = input("Le tienes  miedo a la oscuridad? (Si-No) ")
miedo_oscuridad = miedo_oscuridad.strip().lower() == "si"

if not miedo_oscuridad and edad >= 10:
    print("Puedes entrar a la casa de los espejos")

else:
    print("No puedes entrar a la casa de los espejos")
