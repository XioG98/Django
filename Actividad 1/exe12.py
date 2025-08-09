#Desarrolle un programa que determine si un número es divisible entre 3, 5 y 7
numero = int(input("Ingrese un número: "))

if numero % 3 == 0 and numero % 5 == 0 and numero % 7 == 0:
    print("El número es divisible entre 3, 5 y 7.")
else:
    print("El número NO es divisible entre 3, 5 y 7.")
