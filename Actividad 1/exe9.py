# Desarrolle un programa que verifique si una letra es la inicial de una palabra

# .strip() elimnia los espacios en blanco
palabra = input("Ingrese una palabra: ").strip()

letra = input("Ingrese una letra: ").strip()

if len(letra) != 1:
    print("Error: Debe ingresar solo una letra")
else:
    if palabra and letra.lower() == palabra[0].lower():
        print(f"La letra '{letra}' SÍ es la inicial de la palabra '{palabra}'.")
    else:
        print(f"La letra '{letra}' NO es la inicial de la palabra '{palabra}'.")
