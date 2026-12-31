N=int(input())
A=''
for i in range(2*N-1):
    A+=input()
print(eval(A.replace('/','//')))