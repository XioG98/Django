# Mostrar todos los divisores de un número ingresado por el usuario

numero = int(input("Ingresa un número: "))
print(f"Divisores de {numero}:")
for i in range(1, numero + 1):
    if numero % i == 0:
        print(i)
