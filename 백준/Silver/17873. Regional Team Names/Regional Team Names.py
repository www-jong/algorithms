S=input()
if '-' not in S:
    print('NO')
else:
    A,B=S.split('-',1)
    print('YES' if 2<=len(A)<=8 and 1<=len(B)<=24 else 'NO')