S=input()[:5]
res=0
for i in range(int(input())):
    A=input()[:5]
    if A==S:
        res+=1
print(res)