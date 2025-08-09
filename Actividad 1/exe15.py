#15. Desarrolle un programa que determine si una cadena es un palíndromo

palabra = input("Ingrese una palabra o frase: ").lower().replace(" ","")
es_palindromo = True

for i in range(len(palabra)//2):
   if palabra[i] != palabra[-(i+1)]:
      es_palindromo = False

if es_palindromo :
   print("El texto ingresado es palíndromo")
else:
   print("El texto ingresado no es palídromo")