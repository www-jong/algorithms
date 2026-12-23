from math import factorial as f
N=int(input())
print(f(2*N)//(f(N)**2)%1000000007,N**2)