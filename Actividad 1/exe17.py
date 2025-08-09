#17. Desarrolle un programa que verificar si un número es capicúa (palíndromo numérico)

num = input("Ingrese un numero: ")

es_capicua = True

for i in range(len(num)//2):
    if num[i] != num[-(i+1)]:
        es_capicua = False

if es_capicua:
    print("El numero es capicúa")
else:
    print("El número no es capicúa")