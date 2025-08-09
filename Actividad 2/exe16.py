#16. Leer edades hasta que se ingrese una mayor a 100, y calcular el promedio de las edades válidas

suma = 0
contador = 0
while True:
    edad = int(input("Ingresa una edad: "))
    if edad > 100:
        break
    suma += edad
    contador += 1
if contador > 0:
    print("Promedio de edades:", suma / contador)
else:
    print("No se ingresaron edades válidas.")
