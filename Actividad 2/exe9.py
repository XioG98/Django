# Invertir una cadena sin usar funciones predefinidas

cadena = input("Ingresa una cadena: ")
invertida = ""
for caracter in cadena:
    invertida = caracter + invertida
print("Cadena invertida:", invertida)
