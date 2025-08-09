#18. Solicitar al usuario un número entre 1 y 10, validando la entrada con un while

numero = 0
while numero < 1 or numero > 10:
    numero = int(input("Ingresa un número entre 1 y 10: "))
print("Número válido:", numero)
