t=int(input())
h= t//3600
s=t%3600
m=s//60
se=s%60
print(f"{h}:{m}:{se}")