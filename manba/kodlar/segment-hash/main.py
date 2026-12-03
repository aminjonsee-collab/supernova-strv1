# Segment daraxtida dinamik palindrom hash
# Kirish/chiqish: s; q; 1 i c yangilash, 2 l r [l,r) palindrom so‘rovi → YES/NO
# Murakkablik: O(n+q log n) vaqt, O(n) xotira (ehtimoliy)
# Bir modul; adversarial kolliziyaga kafolat yo‘q.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0];n=len(s);size=1;mod=1000000007;b=911382323
    while size<n:size*=2
    pw=[1]*(n+1)
    for i in range(n):pw[i+1]=pw[i]*b%mod
    # Tugun (oldinga hash, orqaga hash, haqiqiy uzunlik).
    def merge(x,y):return ((x[0]*pw[y[2]]+y[0])%mod,(y[1]*pw[x[2]]+x[1])%mod,x[2]+y[2])
    tree=[(0,0,0)]*(2*size)
    for i,c in enumerate(s):tree[size+i]=(ord(c),ord(c),1)
    for i in range(size-1,0,-1):tree[i]=merge(tree[2*i],tree[2*i+1])
    out=[]
    for line in a[2:2+int(a[1])]:
        t,x,y=line.split();i=int(x)
        if t=='1':
            i+=size;tree[i]=(ord(y),ord(y),1);i//=2
            while i:tree[i]=merge(tree[2*i],tree[2*i+1]);i//=2
        else:
            l=i+size;r=int(y)+size;left=right=(0,0,0)
            # TUZOQ: merge kommutativ emas; o‘ng yig‘indi oldiga qo‘shiladi.
            while l<r:
                if l&1:left=merge(left,tree[l]);l+=1
                if r&1:r-=1;right=merge(tree[r],right)
                l//=2;r//=2
            v=merge(left,right);out.append('YES' if v[0]==v[1] else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
