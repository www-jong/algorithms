import sys
input=sys.stdin.readline

N,Q=map(int,input().split())
q=list(map(int,input().split()))
idx=0
for i in range(Q):
    query=list(map(int,input().split()))
    if query[0]==1:
        a,b,c=query
        q[(b-1+idx)%N]+=c
    else:
        a,b=query
        if a==2:
            idx=(idx-b)%N
        else:
            idx=(idx+b)%N

print(*(q[idx:]+q[:idx]))