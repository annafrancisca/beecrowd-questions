i, f = map(int, input().split())
dminima = 1
dmaxima = 24

if i == f:
    total = 24
    print('O JOGO DUROU {} HORA(S)'.format(total))
if i < f:
    total = f - i
    print('O JOGO DUROU {} HORA(S)'.format(total))
if i > f:
    f = 24 + f
    total = f - i
    print('O JOGO DUROU {} HORA(S)'.format(total))
