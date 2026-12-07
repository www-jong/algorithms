N=int(input())
li=[*map(int,input().split())]
a,b=sum(li[::2]),sum(li[1::2])
if len(li)<=3 and a!=b:
    if len(li)==3 and b==a+1:
        print(1)
    else:
        print(-1)
else:
    print(abs(a-b))