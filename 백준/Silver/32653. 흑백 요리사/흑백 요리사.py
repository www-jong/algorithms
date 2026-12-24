from math import lcm

N=int(input())
li=list(map(lambda x:2*int(x),input().split()))
print(lcm(*li))