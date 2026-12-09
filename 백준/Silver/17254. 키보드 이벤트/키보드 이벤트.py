N,M=map(int,input().split())
li=[]
for i in range(M):
    a,b,c=input().split()
    a=int(a)
    b=int(b)
    li.append((a,b,c))
li.sort(key=lambda x:(x[1],x[0]))
res=''
for i in li:
    res+=i[2]
print(res)