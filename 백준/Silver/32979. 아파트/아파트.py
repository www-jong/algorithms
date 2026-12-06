import sys
input=sys.stdin.readline

N=int(input())
T=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
idx=0
for i in B:
    idx=(idx+i-1)%len(A)
    print(A[idx],end=' ')