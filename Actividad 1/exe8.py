# Desarrolle un programa que compruebe si el producto de dos números es negativo

print("A continuación, ingrese dos numeros, e identificaremos si su producto es negativo")
num1 = int(input("Digite el primer numero a sumar: "))
num2 = int(input("Digite el segundo numero a sumar: "))

if num1 * num2 < 0 :
    print("El producto de los dos numeros ingresados es negativo")

else:
    print("El producto de los dos numeros ingresados es positivo")