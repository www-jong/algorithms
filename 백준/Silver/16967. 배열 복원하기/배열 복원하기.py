import sys
input=sys.stdin.readline

H,W,X,Y=map(int,input().split())
B=[[*map(int,input().split())] for _ in range(H+X)]
A=[[-1]*W for _ in range(H)]
tmp=set()
for x in range(X,H):
    for y in range(Y,W):
        tmp.add((x,y))

for x in range(H+X):
    for y in range(W+Y):
        if 0<=x<H and 0<=y<W:
            if (x,y) not in tmp:
                A[x][y]=B[x][y]
        elif X<=x<H+X and Y<=y<W+Y:
            if (x,y) not in tmp:
                A[x-X][y-Y]=B[x][y]
for x in range(X,H):
    for y in range(Y,W):
        if A[x][y]==-1:
            if X<=x and Y<=y and A[x-X][y-Y]!=-1:
                A[x][y]=B[x][y]-A[x-X][y-Y]
for i in A:
    print(*i)
