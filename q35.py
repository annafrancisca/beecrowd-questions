salario = float(input())

if salario >= 0 and salario <= 400.00:
    novo_salario = salario * 1.15
    valor_reajuste = novo_salario - salario
    percentual_reajuste = 15
elif salario > 400.00 and salario <= 800.00:
    novo_salario = salario * 1.12
    valor_reajuste = novo_salario - salario
    percentual_reajuste = 12
elif salario > 800.00 and salario <= 1200.00:
    novo_salario = salario * 1.10
    valor_reajuste = novo_salario - salario
    percentual_reajuste = 10
elif salario > 1200.00 and salario <= 2000.00:
    novo_salario = salario * 1.07
    valor_reajuste = novo_salario - salario
    percentual_reajuste = 7
elif salario > 2000:
    novo_salario = salario * 1.04
    valor_reajuste = novo_salario - salario
    percentual_reajuste = 4
print('Novo salario: {:.2f}'.format(novo_salario))
print('Reajuste ganho: {:.2f}'.format(valor_reajuste))
print('Em percentual: {} %'.format(percentual_reajuste))