import math # la deu certo assim
x1,y1=map (float,input().split())
x2,y2=map(float,input().split())
di=math.sqrt((x2-x1)**2+(y2-y1)**2)
print(f"{di:.4f}")