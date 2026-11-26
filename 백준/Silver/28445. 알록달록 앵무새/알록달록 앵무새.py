a,b=input().split()
c,d=input().split()
s={a,b,c,d}
li=set()
for i in s:
    for j in s:
        li.add(i+' '+j)
li=sorted(list(li))
for i in li:
    print(i)