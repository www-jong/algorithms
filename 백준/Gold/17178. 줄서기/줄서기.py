N=int(input())

q=[]
li=[]
s=[]
for i in range(N):
    tmp=input().split()
    for j in tmp:
        a,b=j.split('-')
        b=b.zfill(3)
        li.append((a,b))
        s.append((a,b))
li=li[::-1]
s.sort()
idx=0

while li or q:
    flag=0
    if li and li[-1]==s[idx]:
        li.pop()
        idx+=1
        flag=1
    elif q and q[-1]==s[idx]:
        q.pop()
        idx+=1
        flag=1
    elif li:
        q.append(li.pop())
        flag=1

    if not flag:
        print('BAD')
        exit()
print('GOOD')