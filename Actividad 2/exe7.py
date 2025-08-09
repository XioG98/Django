# Calcular el factorial de un número dado

numero = int(input("Ingresa un número: "))
factorial = 1
for i in range(1, numero + 1):
    factorial *= i
print("Factorial:", factorial)
