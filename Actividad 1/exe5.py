# Desarrolle un programa que verifique si el área de un rectángulo supera 100

print("Hallaremos el área de un rectangulo")
base = int(input("Digite la base del rectangulo en cm: "))
altura = int(input("Digite la altura del rectangulo en cm: "))
area = base * altura
print(f"El area del rectangulo es de: {area} cm²")
if (area > 100):
    print("El area del rectangulo es mayor a 100cm²")
else:
    print("El area del rectangulo no supera los 100cm²")