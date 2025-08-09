#19. Desarrolle un programa que determine si una cadena contiene todas las vocales

cadena = input("Ingresa una cadena: ").lower()
vocales = "aeiou"
contiene_todas = True

for vowel in vocales:
    if vowel not in cadena:
        contiene_todas = False
        break

print("Contiene todas las vocales." if contiene_todas else "No contiene todas las vocales.")
