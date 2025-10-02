X = int(input())
Y = int(input())
somaimpares = 0
if X > Y:
    X, Y = Y, X #troco os valores p garantir q y vai ser maior q x
for num in range(X+1, Y): #numero dps de x ate antes de y
    if num % 2 != 0:
        somaimpares += num

print(somaimpares)