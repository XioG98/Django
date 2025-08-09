# Contar cuántos elementos de una lista son mayores que 10

list = [5, 12, 3, 20, 8, 15]
count = 0
for num in list:
    if num > 10:
        count += 1
print("Elementos mayores que 10:", count)
