i = 1
j = 7

for i in range(1, 10, 2):
    jinicio = i + 6
    jfim = jinicio - 2
    for j in range(jinicio, jfim - 1, -1): #agr o j aumenta a cada grupo.
        print('I={} J={}'.format(i, j))