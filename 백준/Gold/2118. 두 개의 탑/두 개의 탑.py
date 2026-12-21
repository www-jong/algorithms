import sys
input=sys.stdin.readline

N=int(input())
li=[int(input()) for _ in range(N)]

d=[0]*(N+1)
for i in range(N):
    d[i+1]=d[i]+li[i]
res=0
tot=d[N]

for i in range(1,N+1):
    st,end=i,N
    while st<=end:
        mid=(st+end)//2
        le=d[mid]-d[i-1]
        ri=tot-le
        if le<ri:
            st=mid+1
        else:
            end=mid-1
        res=max(res,min(le,ri))
print(res)