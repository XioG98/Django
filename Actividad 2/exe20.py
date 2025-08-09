#20. Leer 10 números e informar cuántos son positivos, cuántos negativos y cuántos ceros

positivos = negativos = ceros = 0
for _ in range(10):
    numero = int(input("Ingresa un número: "))
    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        ceros += 1
print("Positivos:", positivos)
print("Negativos:", negativos)
print("Ceros:", ceros)
