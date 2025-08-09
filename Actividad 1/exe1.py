# Desarrolle un programa que determine si tres longitudes pueden formar un 
# triángulo y, en caso afirmativo, clasificarlo (equilátero, isósceles o escaleno).

lado1 = int(input("Digite la medida del lado 1 del triangulo en cm: "))
lado2 = int(input("Digite la medida del lado 2 del triangulo en cm: "))
lado3 = int(input("Digite la medida del lado 3 del triangulo en cm: "))

if (lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1): 
    print("Es posible contruir el triangulo.")
    if ((lado1 == lado2 and lado1 != lado3) or (lado1 == lado3 and lado1 != lado2) or (lado2 == lado3 and lado2 != lado1)):
        print("Es un triangulo isosceles")
    elif (lado1 == lado2 and lado1 == lado3):
        print("Es un triangulo equilatero")
    else:
        print("Es un triangulo escaleno")
else:
    print("Las medidas ingresadas NO pueden construir un triangulo")