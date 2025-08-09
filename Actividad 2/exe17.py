#17. Determinar si un número ingresado es primo utilizando un ciclo while

numero = int(input("Ingresa un número: "))
if numero <= 1:
    print("No es primo")
else:
    i = 2
    es_primo = True
    while i < numero:
        if numero % i == 0:
            es_primo = False
            break
        i += 1
    print("Es primo" if es_primo else "No es primo")
