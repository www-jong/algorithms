import sys
input=sys.stdin.readline
d=[0,0,1,-1]
res=0
def func(x,y,visit,cnt,move):
    global res
    res=max(res,cnt)
    if move==T:
            return
    for i in range(4):
        nx,ny=x+d[i],y+d[3-i]
        if 0<=nx<R and 0<=ny<C and li[nx][ny]!='#':
            if li[nx][ny]=='S' and (nx,ny) not in visit:
                func(nx,ny,visit|{(nx,ny)},cnt+1,move+1)
            else:
                func(nx,ny,visit,cnt,move+1)


R,C,T=map(int,input().split())
li=[]
st=[0,0]
for i in range(R):
    tmp=input().rstrip()
    for j in range(C):
        if tmp[j]=='G':
            st=[i,j]
    li.append(tmp)

func(st[0],st[1],set(),0,0)
print(res)