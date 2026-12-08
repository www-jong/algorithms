d={'B':0,'S':1,'G':2,'P':3,'D':4}
N=int(input())
li=input().split()
li2=sorted(li,key=lambda x:(d[x[0]],-int(x[1:])))
check=[li[i] for i in range(N) if li[i]!=li2[i]]
if check:
    print('KO')
    print(*sorted(check,key=lambda x:(d[x[0]],-int(x[1:]))),sep=' ')
else:
    print('OK')