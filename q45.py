contpar = 0
contimpar = 0
contpos = 0
contneg =0
for i in range(5):
    n = int(input())
    if n % 2 == 0:
        contpar += 1
    else:
        contimpar += 1
    if n > 0:
        contpos += 1
    elif n < 0:
        contneg += 1
    i+=1
    
print('{} valor(es) par(es)'.format(contpar))
print('{} valor(es) impar(es)'.format(contimpar))
print('{} valor(es) positivo(s)'.format(contpos))
print('{} valor(es) negativo(s)'.format(contneg))
