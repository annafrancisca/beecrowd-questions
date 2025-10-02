lista = []
contar = 0
for i in range(6):
    num = float(input())
    if num > 0:
        lista.append(num)
        contar = len(lista)
print(f'{contar} valores positivos')