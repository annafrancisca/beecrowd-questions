valor=float(input())
n= int(valor*100)
cem=n//10000
so=n%10000
cinq=so//5000
so=so%5000
v=so//2000
so=so%2000
d=so//1000
so=so%1000
ci=so//500
so=so%500
do=so//200
so=so%200
u=so//100
so=so%100
z5=so//50
so=so%50
v5=so//25
so=so%25
zd=so//10
so=so%10
zc=so//5
so=so%5
z1=so//1
print("NOTAS:")
print(f"{cem} nota(s) de R$ 100.00")
print(f"{cinq} nota(s) de R$ 50.00")
print(f"{v} nota(s) de R$ 20.00")
print(f"{d} nota(s) de R$ 10.00")
print(f"{ci} nota(s) de R$ 5.00")
print(f"{do} nota(s) de R$ 2.00")
print("MOEDAS:")
print(f"{u} moeda(s) de R$ 1.00")
print(f"{z5} moeda(s) de R$ 0.50")
print(f"{v5} moeda(s) de R$ 0.25")
print(f"{zd} moeda(s) de R$ 0.10")
print(f"{zc} moeda(s) de R$ 0.05")
print(f"{z1} moeda(s) de R$ 0.01")