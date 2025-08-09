# Sumar todos los dígitos de un número entero ingresado por el usuario

numero = input("Ingresa un número entero: ")
suma = 0
for digito in numero:
    suma += int(digito)
print("Suma de dígitos:", suma)
