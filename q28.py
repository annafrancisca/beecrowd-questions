eixoX, eixoY = map(float, input().split())

if eixoX == 0.0 and eixoY == 0.0:
    print('Origem')
elif eixoX == 0.0:  #ponto tá no eixo Y
    print('Eixo Y')
elif eixoY == 0.0:  #ponto ta no eixo X
    print('Eixo X')
elif eixoX > 0 and eixoY > 0:
    print('Q1')
elif eixoX < 0 and eixoY > 0:
    print('Q2')
elif eixoX < 0 and eixoY < 0:
    print('Q3')
else:  #eixoX > 0 and eixoY < 0
    print('Q4')