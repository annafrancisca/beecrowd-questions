x = int(input())
cont = 0
num = 0

if x % 2 == 0:
    num = x + 1
else:
    num = x

while cont < 6:
    print(num)
    num += 2 #pula de 2 em 2 e ai vai p peoximo impar
    cont += 1
