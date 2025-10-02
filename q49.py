n = int(input())
contin = 0
contout = 0
for i in range(n):
    x = int(input())
    if 10 <= x <= 20:
        contin += 1
    else:
        contout += 1
    i+=1

print('{} in'.format(contin))
print('{} out'.format(contout))