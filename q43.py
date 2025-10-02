lista = []
contar = 0
soma = 0
for i in range(6):
    num = float(input())
    if num > 0:
        lista.append(num)
        contar = len(lista)
        soma = sum(lista)
        media = soma/contar
print('{} valores positivos'.format(contar))
print('{:.1f}'.format(media))