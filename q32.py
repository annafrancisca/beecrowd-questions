valores = list(map(float, input().split())) #lendo tds valores da lista

valores.sort(reverse=True) #ordenando em ordem decrescente

A, B, C = valores #to atribuindo as variaveis aos valores da lista ordenados, ai o A vai ser o maiorr

if A >= (B+C):
    print('NAO FORMA TRIANGULO')
else:
    if A ** 2 == B ** 2 + C ** 2:
        print('TRIANGULO RETANGULO')
    elif A ** 2 > B ** 2 + C ** 2:
        print('TRIANGULO OBTUSANGULO')
    elif A ** 2 < B ** 2 + C ** 2:
        print('TRIANGULO ACUTANGULO')
    
    if A == B == C:
        print('TRIANGULO EQUILATERO')
    elif A == B or B == C or C == A:
        print('TRIANGULO ISOSCELES')
