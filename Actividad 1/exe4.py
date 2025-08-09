# Desarrolle un programa que compruebe si un string contiene al menos un número

frase = input("A continuación, digite una frase: ")
#La funcion any, toma como argumento un iterable, y si al menos uno de los elementos es true, devuelve un true.
#Entonces, se evalua como array el string, donde letra corresponde a la letra iterante

if any(letra.isdigit() for letra in frase):
    print("Su frase contiene al menos un número.")
else:
    print("Su frase no contiene números.")