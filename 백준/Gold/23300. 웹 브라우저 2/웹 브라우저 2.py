import sys
from collections import deque
input=sys.stdin.readline

N,Q=map(int,input().split())
bq=deque()
fq=deque()
now=-1
for i in range(Q):
    li=input().split()
    if li[0]=='B':
        if bq:
            fq.append(now)
            now=bq.pop()
    elif li[0]=='F':
        if fq:
            bq.append(now)
            now=fq.pop()
    elif li[0]=='A':
        fq.clear()
        if now!=-1:
            bq.append(now)
        now=li[1]
    else:
        nbq=deque()
        for i in bq:
            if not nbq or nbq[-1]!=i:
                nbq.append(i)
        bq=nbq
print(now)
print(*reversed(bq) if bq else [-1])
print(*reversed(fq) if fq else [-1])
