codigo, quantidade = map(int, input().split())
if codigo == 1:
    preco = 4.00
    total = preco * quantidade
    print("Total: R$ {:.2f}".format(total))
elif codigo == 2:
    preco = 4.50
    total = preco * quantidade
    print("Total: R$ {:.2f}".format(total))
elif codigo == 3:
    preco = 5.00
    total = preco * quantidade
    print("Total: R$ {:.2f}".format(total))
elif codigo == 4:
    preco = 2.00
    total = preco * quantidade
    print("Total: R$ {:.2f}".format(total))
elif codigo == 5:
    preco = 1.50
    total = preco * quantidade
    print("Total: R$ {:.2f}".format(total))
