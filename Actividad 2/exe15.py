#15. Mostrar la serie de Fibonacci hasta que el valor supere los 1000

a, b = 0, 1
while a <= 1000:
    print(a)
    a, b = b, a + b
