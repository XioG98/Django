# Desarrolle un programa que verifique si la suma de tres números es par

print("A continuación, ingrese tres numeros, e identificaremos si su suma es par")
num1 = int(input("Digite el primer numero a sumar: "))
num2 = int(input("Digite el segundo numero a sumar: "))
num3 = int(input("Digite el tercer numero a sumar: "))

if ((num1 + num2 + num3) % 2 ==0):
    print("La suma de los 3 valores ingresados es par")
else:
    print("La suma de los 3 valores ingresados es impar")
