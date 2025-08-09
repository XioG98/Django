# Leer 5 números ingresados por el usuario y mostrar el promedio

suma = 0
for _ in range(5):
    numero = float(input("Ingresa un número: "))
    suma += numero
print("Promedio:", suma / 5)
