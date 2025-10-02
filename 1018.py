n=int(input())
cem=n//100
so=n%100
cinq=(n%100)//50
v=(so%50)//20
s=(so%50)%20
d=(s%20)//10
so2=(s%20)%10
ci=so2//5
s2=so2%5
do=s2//2
so3=s2%2
u=so3//1
print(n)
print(f"{cem} nota(s) de R$ 100,00")
print(f"{cinq} nota(s) de R$ 50,00")
print(f"{v} nota(s) de R$ 20,00")
print(f"{d} nota(s) de R$ 10,00")
print(f"{ci} nota(s) de R$ 5,00")
print(f"{do} nota(s) de R$ 2,00")
print(f"{u} nota(s) de R$ 1,00")
