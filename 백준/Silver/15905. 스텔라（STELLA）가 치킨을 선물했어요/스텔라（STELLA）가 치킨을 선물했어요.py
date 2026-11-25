N=int(input())

li=[list(map(int,input().split())) for _ in range(N)]
li.sort(key=lambda x:(-x[0],x[1]))
tar=li[4][0]
cnt=0
for i in li[5:]:
    if i[0]==tar:
        cnt+=1
    else:
        break
print(cnt)