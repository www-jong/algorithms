n=int(input())
li=[0]*(500001)
s=map(int,input().split())
for i in s:
    li[i]+=1
print(max(li))