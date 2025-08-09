# Contar cuántos números se ingresan antes de escribir un cero

contador = 0
while True:
    numero = int(input("Ingresa un número: "))
    if numero == 0:
        break
    contador += 1
print("Cantidad de números ingresados antes del 0:", contador)
