#vou converter td p segundo, fazer calculo e dps converter de volta

dia_inicio = int(input().split()[1]) #quebra em lista e pega indicie 1, dps converte p inteiro q é o dia
hora_inicio, minuto_inicio, segundo_inicio = map(int, input().split(" : "))

dia_fim = int(input().split()[1])
hora_fim, minuto_fim, segundo_fim = map(int, input().split(" : "))

#conversao segundo
inicio_totalS = (dia_inicio * 24 * 3600) + (hora_inicio * 3600) + (minuto_inicio * 60) + segundo_inicio
fim_totalS = (dia_fim * 24 * 3600) + (hora_fim * 3600) + (minuto_fim * 60) + segundo_fim

difS = fim_totalS - inicio_totalS

#converter de volta
dias = difS // (24*3600) #: segundos em um dia
difS %= (24*3600) #resto dos segundos dps de remover o das horas

horas = difS//3600
difS %= 3600

minutos = difS // 60
segundos = difS % 60

print('{} dia(s)'.format(dias))
print('{} hora(s)'.format(horas))
print('{} minuto(s)'.format(minutos))
print('{} segundo(s)'.format(segundos))
