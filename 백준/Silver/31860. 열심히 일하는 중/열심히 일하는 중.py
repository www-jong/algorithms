import sys,heapq
input=sys.stdin.readline

N,M,K=map(int,input().split())
hq=[]
Y=0
li=[]
for i in range(N):
    D=int(input())
    heapq.heappush(hq,-D)


while hq:
    P=-heapq.heappop(hq)
    Y=(Y//2)+P
    li.append(Y)

    P-=M
    if K<P:
        heapq.heappush(hq,-P)
print(len(li))
for i in li:
    print(i)