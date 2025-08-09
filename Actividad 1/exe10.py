# Desarrolle un programa que valide si una frase termina en un signo de exclamación o interrogación


frase = input("Ingrese una frase: ").strip()
#.endswith("!") y.endswith("?") devuelven true si alguna se cumple
if frase.endswith("!"):
    print("La frase termina en un signo de exclamación.")
elif frase.endswith("?"):
        print("La frase termina en un signo de interrogación.")
else:
    print("La frase NO termina en un signo de exclamación ni interrogación.")
