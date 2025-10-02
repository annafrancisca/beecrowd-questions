pares = []
contar = 0

for i in range(5):
    n = int(input())
    if n % 2 == 0:
        pares.append(n)
    contar = len(pares)

print('{} valores pares'.format(contar))