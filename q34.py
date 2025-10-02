h1, m1, h2, m2 = map(int, input().split())

#conversao p min
inicio_minutos = h1 * 60 + m1
fim_minutos = h2 * 60 + m2

diferenca_minutos = fim_minutos - inicio_minutos

if fim_minutos > inicio_minutos:
    diferenca_minutos = fim_minutos - inicio_minutos
else:
    diferenca_minutos = (24*60 - inicio_minutos) + fim_minutos
#converter de volta
totalhoras = diferenca_minutos // 60
totalminutos = diferenca_minutos % 60

print('O JOGO DUROU {} HORA(S) E {} MINUTO(S)'.format(totalhoras, totalminutos))
   

