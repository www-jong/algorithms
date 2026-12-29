import sys
input=sys.stdin.readline

N=int(input())
li=list(map(int,input().split()))

for i in range(N-2,-1,-1):
    if li[i]>li[i+1]:
        li[i]=li[i+1]
print(sum(li))