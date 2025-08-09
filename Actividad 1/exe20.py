#20. Desarrolle un programa que verifique si el segundo número es un factor del primero

num1 = int(input("Ingrese un primer numero: "))
num2 = int(input("Ingrese un segundo numero: "))

if num1 % num2 == 0 :
    print(f"El numero {num2} es factor del numero {num1}")
else:
    print(f"El numero {num2} no es factor del numero {num1}")