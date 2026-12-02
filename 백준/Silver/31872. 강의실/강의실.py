N,K=map(int,input().split())
A=[0]+sorted(list(map(int,input().split())))
res=[]
for i in range(N,0,-1):
    res.append(A[i]-A[i-1])

print(sum(sorted(res,reverse=True)[K:]))