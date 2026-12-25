import sys
input=sys.stdin.readline

N=int(input())
P=list(map(int,input().split()))
li=[list(map(int,input().split())) for _ in range(N)]
li.sort()
t=[1,0]
res=0
flag=1

for i,j in li:
    if P[i-1]>0:
        res+=j
        P[i-1]-=1
        if flag:
            flag=0
        else:
            res+=abs(j-t[1]) if t[0]==i else 60
        t=[i,j]
print(res)