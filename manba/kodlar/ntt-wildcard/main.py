# Joker belgili moslashtirish: NTT (FFT ning modular varianti)
# Kirish/chiqish: matn; namuna (a-z va ?, bo‘sh emas, uzunligi ≤100000) → moslik indekslari
# Murakkablik: O(N log N) vaqt, O(N) xotira, N=keyingi 2 darajasi
# Kompleks sonli FFT emas; aniq NTT. N ≤ 2^23 bo‘lishi kerak, m ≤ 100000.
import sys
from collections import deque, Counter
from bisect import bisect_left

M=998244353; G=3

def ntt(a,inverse):
    # Bit-reversal va butterfly; teskari o‘zgartirishda n ga bo‘lamiz. O(N log N).
    n=len(a);j=0
    for i in range(1,n):
        bit=n>>1
        while j&bit:j^=bit;bit>>=1
        j^=bit
        if i<j:a[i],a[j]=a[j],a[i]
    k=2
    while k<=n:
        root=pow(G,(M-1)//k,M)
        if inverse:root=pow(root,M-2,M)
        for i in range(0,n,k):
            w=1
            for j in range(i,i+k//2):
                u=a[j];v=a[j+k//2]*w%M;a[j]=(u+v)%M;a[j+k//2]=(u-v)%M;w=w*root%M
        k*=2
    if inverse:
        inv=pow(n,M-2,M)
        for i in range(n):a[i]=a[i]*inv%M

def conv(x,y):
    n=1
    while n<len(x)+len(y)-1:n*=2
    x=x+[0]*(n-len(x));y=y+[0]*(n-len(y));ntt(x,False);ntt(y,False)
    for i in range(n):x[i]=x[i]*y[i]%M
    ntt(x,True);return x

def solve(a):
    s,p=a;m=len(p)
    if m>len(s):return ''
    x=[ord(c)-96 for c in s];y=[0 if c=='?' else ord(c)-96 for c in p[::-1]]
    # Sum (s-p)^2 faqat joker bo‘lmagan joylar: ikki konvolyutsiya.
    u=conv([v*v for v in x],[int(v!=0) for v in y]);v=conv(x,y);z=sum(t*t for t in y)
    # 625*m < M; shuning uchun modular nol aniq nolga teng.
    return ' '.join(str(i) for i in range(len(s)-m+1) if (u[i+m-1]-2*v[i+m-1]+z)%M==0)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
