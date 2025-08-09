# Pedir una contraseña y repetir la solicitud hasta que se ingrese la correcta

contraseña_correcta = "secreta"
while True:
    entrada = input("Ingresa la contraseña: ")
    if entrada == contraseña_correcta:
        print("Contraseña correcta.")
        break
