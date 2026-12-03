# Kompleks FFT bilan joker qidirish
# Kirish/chiqish: s; p (a-z, ?) → moslik indekslari
# Murakkablik: O(N log N) vaqt, O(N) xotira; floating-point yaxlitlash xavfi
import sys
import math, cmath
def fft(a,inv):
    # Bit-reversal va Cooley–Tukey; teskari yo‘nalishda N ga bo‘lamiz.
    n=len(a);j=0
    for i in range(1,n):
        bit=n>>1
        while j&bit:j^=bit;bit>>=1
        j^=bit
        if i<j:a[i],a[j]=a[j],a[i]
    k=2
    while k<=n:
        root=cmath.exp((2j if inv else -2j)*math.pi/k)
        for i in range(0,n,k):
            w=1
            for j in range(i,i+k//2):
                u=a[j];v=a[j+k//2]*w;a[j]=u+v;a[j+k//2]=u-v;w*=root
        k*=2
    if inv:
        for i in range(n):a[i]/=n

def conv(x,y):
    n=1
    while n<len(x)+len(y)-1:n*=2
    a=list(map(complex,x))+[0j]*(n-len(x));b=list(map(complex,y))+[0j]*(n-len(y));fft(a,False);fft(b,False)
    for i in range(n):a[i]*=b[i]
    fft(a,True);return [round(v.real) for v in a]

def solve(a):
    s,p=a;m=len(p)
    if m>len(s):return ''
    x=[ord(c)-96 for c in s];y=[0 if c=='?' else ord(c)-96 for c in p[::-1]]
    u=conv([v*v for v in x],[int(v!=0) for v in y]);v=conv(x,y);z=sum(t*t for t in y)
    return ' '.join(str(i) for i in range(len(s)-m+1) if u[i+m-1]-2*v[i+m-1]+z==0)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
