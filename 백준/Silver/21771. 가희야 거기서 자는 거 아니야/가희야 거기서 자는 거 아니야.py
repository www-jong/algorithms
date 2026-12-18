R,C=map(int,input().split())
rg,cg,rp,cp=map(int,input().split())
cnt=0
for i in range(R):
    cnt+=input().count('P')

print(1 if cnt<rp*cp else 0)