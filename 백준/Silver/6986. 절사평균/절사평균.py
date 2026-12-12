N,K=map(int,input().split())
li=list(float(input()) for _ in range(N))
li.sort()
res1=sum(li[K:N-K])/(N-K*2)
res2=(sum(li[K:N-K])+li[K]*K+li[N-K-1]*K)/N
print(f"{res1+1e-10:.2f}\n{res2+1e-10:.2f}")