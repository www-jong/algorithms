import sys
from itertools import product
input=sys.stdin.readline

N=int(input())
res=0
for i in product(['0','1','2'],repeat=N):
    if i[0]=='0':
        continue
    if int(''.join(i))%3==0:
        res+=1
print(res)