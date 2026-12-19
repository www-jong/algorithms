from itertools import permutations
X=list(input())

li=list(set(permutations(X,len(X))))
li.sort()

res=[''.join(i) for i in li]
idx=res.index(''.join(X))
print(res[idx+1] if idx+1<len(res) else 0)