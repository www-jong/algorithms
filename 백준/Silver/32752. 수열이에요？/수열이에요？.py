N,L,R=map(int,input().split())
li=list(map(int,input().split()))
li2=li[:L-1]+sorted(li[L-1:R])+li[R:]
print(1 if sorted(li)==li2 else 0)