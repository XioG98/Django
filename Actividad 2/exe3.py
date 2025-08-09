# Imprimir los 10 primeros números de la serie de Fibonacci

a, b = 0, 1
for _ in range(10):
    print(a)
    a, b = b, a + b
