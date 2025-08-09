# Desarrolle un programa que verifique si un número es múltiplo de 9 o contiene el dígito 9

numero = int(input("Ingrese un número: "))

if numero % 9 == 0:
    print("El número es múltiplo de 9 ")
elif '9' in str(abs(numero)):
    print("El número contiene el dígito 9.")
else:
    print("El número NO es múltiplo de 9 ni contiene el dígito 9.")
