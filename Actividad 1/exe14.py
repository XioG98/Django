#Desarrolle un programa que verifique si una palabra tiene la misma cantidad de vocales y consonantes

palabra = input("Digite una palabra: ").lower()
vocales = "aeiou"
contador_vocales = 0
contador_consonantnes = 0

for letra in palabra:
    if letra.isalpha():
        if letra in vocales:
            contador_vocales +=1
        else: 
            contador_consonantnes +=1

if contador_consonantnes == contador_vocales:
    print("La palabra ingresada tiene la misma cantidad de vocales y consonantes")
else: 
    print("La palabra ingresada no tiene la misma cantidad de vocales y consonantes")

