# Desarrolle un programa que verifique si una palabra tiene al menos dos vocales distintas

palabra = input("Ingrese una palabra: ").lower()
vocales = set()
#set() guarda solo letras únicas, por eso no se repiten vocales.
for letra in palabra:
    if letra in "aeiou":
        vocales.add(letra)

# Verificamos si hay al menos 2 vocales distintas
if len(vocales) >= 2:
    print(f"La palabra tiene al menos dos vocales distintas: {vocales}")
else:
    print("La palabra NO tiene al menos dos vocales distintas.")