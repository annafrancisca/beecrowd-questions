salario = float(input())

if salario >= 0.00 and salario <= 2000.00:
    print('Isento')
else:
    imposto = 0
    if salario <= 3000.00:
        v_tributavel = salario - 2000.00
        imposto = v_tributavel * 0.08
        print('R$ {:.2f}'.format(imposto))
    elif salario > 3000.00 and salario <= 4500.00:
        imposto = 1000.00 * 0.08
        valor_restante = salario - 3000
        imposto += valor_restante * 0.18
        print('R$ {:.2f}'.format(imposto))
    elif salario > 4500.00:
        imposto = 1000.00 * 0.08
        imposto += 1500 * 0.18
        valor_restante = salario - 4500.00
        imposto += valor_restante * 0.28
        print('R$ {:.2f}'.format(imposto))


        

