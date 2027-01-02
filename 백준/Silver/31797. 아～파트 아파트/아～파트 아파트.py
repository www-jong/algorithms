N,M=map(int,input().split())
li=[]
for i in range(M):
    l,r=map(int,input().split())
    li.append((l,i+1))
    li.append((r,i+1))
li.sort(key=lambda x:x[0])
print(li[N%(2*M)-1][1])