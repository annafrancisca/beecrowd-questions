n=int(input())
coelhos=ratos=sapos=0
for _ in range (n):
    q, tipo=input().split()
    q=int(q)
    tipo=tipo.upper()

    if tipo=='C':
        coelhos+=q
    elif tipo=='R':
        ratos+=q
    elif tipo=='S':
        sapos+=q      


t=coelhos+ratos+sapos
pc=(coelhos/t)*100
pr=(ratos/t)*100
ps=(sapos/t)*100

print(f"Total:{t} cobaias")  
print(f"Total de coelhos :{coelhos}")   
print(f"Total de ratos :{ratos}")
print(f"Total de sapos :{sapos}")
print(f"Percental de coelhos :{pc:.2f} %")   
print(f"Percentual de ratos :{pr:.2f} %")
print(f"Percentual de sapos :{ps:.2f} %")
 