import math
a,b,c=map(float,input().split())
if (a==0):
    print("Impossivel calcular")
else:
    d=(b**2)-4*a*c
    if d<0:
        print("Impossivel calcular")
    else:
        raiz=math.sqrt(d)
        x1=(-b+raiz)/(2*a)
        x2=(-b-raiz)/(2*a)
        print(f"R1 = {x1:.5f}")
        print(f"R2 = {x2:.5f}")
