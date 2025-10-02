N1, N2, N3, N4 = map(float, input().split())
media = (N1*2 + N2*3 + N3*4 + N4*1)/10

if media >= 7.0:
    print('Media: {:.1f}'.format(media))
    print('Aluno aprovado.')
elif media >= 5.0 and media <= 6.9:
    print('Media: {:.1f}'.format(media))
    print('Aluno em exame.')
    nexame = float(input())
    mexame = (nexame + media)/2
    print('Nota do exame: {:.1f}'.format(nexame))
    if mexame >= 5:
        print('Aluno aprovado.')
        print('Media final: {:.1f}'.format(mexame))
    elif mexame < 5:
        print('Aluno reprovado.')
        print('Media final: {:.1f}'.format(mexame))

else:
    print('Media: {:.1f}'.format(media))
    print('Aluno reprovado.')