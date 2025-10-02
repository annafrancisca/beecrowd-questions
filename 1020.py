from datetime import date
i=int(input())
a=365
m=30
ano=i//a 
mes=(i%a)//m
dia=(i%a)%m
print(f"{ano} ano(s)")
print(f"{mes} mes(es)")
print(f"{dia} dia(s)")
