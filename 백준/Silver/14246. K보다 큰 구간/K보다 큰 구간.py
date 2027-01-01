N=int(input())
li=list(map(int,input().split()))
K=int(input())

res=0
now=0
ri=0

for le in range(N):
    while ri<N and now<=K:
        now+=li[ri]
        ri+=1
    if now>K:
        res+=N-ri+1
    now-=li[le]
print(res)