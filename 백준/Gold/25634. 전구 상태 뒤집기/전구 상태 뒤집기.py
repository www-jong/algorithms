N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

sum=0
diff=[]
for i in range(N):
    if B[i]:
        sum+=A[i]
        diff.append(-A[i])
    else:
        diff.append(A[i])

max_val=diff[0]
max_diff=diff[0]
for i in range(1,N):
    max_val=max(diff[i],max_val+diff[i])
    max_diff=max(max_diff,max_val)

print(sum+max_diff)