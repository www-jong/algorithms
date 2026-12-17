import sys
input=sys.stdin.readline

N,M,Q=map(int,input().split())
li=[[[0,-1] for _ in range(M+1)] for _ in range(N+1)]
res=[[i,0,0] for i in range(1,N+1)]
time=[0]*(N+1)
for i in range(Q):
    a,b,c,d=input().split()
    a,b,c=int(a),int(b),int(c)
    if li[b][c][1]!=-1:
        continue
        
    if d=='AC':
        li[b][c][1]=a+20*li[b][c][0]
        res[b-1][1]+=1
        res[b-1][2]+=li[b][c][1]
    else:
        li[b][c][0]+=1
res.sort(key=lambda x:(-x[1],x[2],x[0]))
for i in res:
    print(*i)