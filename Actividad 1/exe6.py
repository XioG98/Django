# Desarrolle un programa que valide si un número tiene una cantidad impar de dígitos

print("Hallaremos si el numero ingresado tiene algun digito impar")
num = int(input("Digite el numero: "))
digitos = len(str(num))
print(digitos)

if digitos % 2 == 1:
    print("La cantidad de digitos que tiene el numero ingresado es impar")
else:
    print("La cantidad de digitos que tiene el numero ingresado es par")
