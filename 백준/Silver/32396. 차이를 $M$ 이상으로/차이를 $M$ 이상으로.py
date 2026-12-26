N,M=map(int,input().split())
li=list(map(int,input().split()))

res=0

for i in range(1,N):
    if abs(li[i]-li[i-1])<M:
        li[i]=float('inf')
        res+=1
print(res)