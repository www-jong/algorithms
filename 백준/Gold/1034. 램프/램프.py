N,M=map(int,input().split())
li=[input() for _ in range(N)]
K=int(input())
d={}
for i in li:
    if i in d:
        d[i][1]+=1
    else:
        d[i]=[i.count('0'),1]
res=0

for k,v in d.items():
    if v[0]<=K and v[0]%2==K%2:
        res=max(res,v[1])
print(res)