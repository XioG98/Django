# Leer números hasta que el usuario ingrese un número negativo, y mostrar la suma total

suma = 0
while True:
    numero = int(input("Ingresa un número: "))
    if numero < 0:
        break
    suma += numero
print("Suma total:", suma)
