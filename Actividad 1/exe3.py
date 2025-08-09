# Desarrolle un programa que determine si una persona puede votar (edad >= 18)

print("A continuación, comprobaremos si puede votar, segun su edad.")
edad = int(input("Digite su edad: "))

if (edad >= 18):
    print("Está habilitado para participar en las votaciones")
else:
    print("Usted es menor de edad, no está habilitado participar en las votaciones")
