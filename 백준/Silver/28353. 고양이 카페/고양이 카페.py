N,K=map(int,input().split())
li=list(map(int,input().split()))
li.sort()
le,ri=0,N-1
res=0
while le<ri:
    if li[le]+li[ri]<=K:
        res+=1
        le+=1
    ri-=1
print(res)