A, B, C = map(int, input().split())
MaiorAB = abs((A + B + abs(A - B))//2)

if  MaiorAB == A and A > C:
    print('{} eh o maior'.format(A))
elif  MaiorAB == B and B > C:
    print('{} eh o maior'.format(B))
else:
    print('{} eh o maior'.format(C))