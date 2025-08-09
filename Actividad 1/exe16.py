#16. Desarrolle un programa que determine si un número tiene exactamente dos dígitos iguales


numero = input("Ingresa un número: ")
contador = False

for digito in numero:
    if numero.count(digito) == 2:
        contador = True

if contador :
    print("Tiene exactamente dos dígitos iguales.")
else:
    print("No tiene exactamente dos dígitos iguales.")
