#. Desarrolle un programa que determine si un número tiene dígitos repetidos

numero = input("Ingrese un numero: ").strip()
digitos = list(numero.lstrip('-+'))
digitos_no_repetidos = set(digitos)

# Verificamos si hay al menos 2 vocales distintas
if len(digitos) != len(digitos_no_repetidos):
    print("El numero ingresado contiene digitos repetidos")
else:
    print("El numero ingresado NO contiene digitos repetidos")