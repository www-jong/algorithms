R,C=map(int,input().split())
li=['']*C
tmp=[input() for _ in range(R)]

for i in range(R-1,-1,-1):
    for j in range(C):
        li[j]+=tmp[i][j]

res=0

for i in range(R):
    s=set()
    for j in range(C):
        li[j]=li[j][:-1]
        s.add(li[j])
    if len(s)==len(li):
        res+=1
    else:
        break
print(res)