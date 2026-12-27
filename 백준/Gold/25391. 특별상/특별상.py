import sys
input=sys.stdin.readline

N,M,K=map(int,input().split())
li=[list(map(int,input().split())) for i in range(N)]
li.sort(key=lambda x:x[1],reverse=True)
res=sum(i[0] for i in li[:K])
tmp=li[K:]
tmp.sort(key=lambda x:x[0],reverse=True)
res+=sum(i[0] for i in tmp[:M])
print(res)