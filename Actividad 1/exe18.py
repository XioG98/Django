#18. Desarrolle un programa que determine si una contraseña es fuerte (longitud >= 8, mayúscula, minúscula y número)

password = input("Ingrese una contraseña de min 8, mayúscula, minúscula y número: ")
es_fuerte = (
    len(password) >= 8 and
    any(c.isupper() for c in password) and
    any(c.islower() for c in password) and
    any(c.isdigit() for c in password)
)

print("Contraseña fuerte." if es_fuerte else "Contraseña débil.")