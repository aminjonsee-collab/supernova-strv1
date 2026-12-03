# Polinomial hash: ikki modul
# Kirish/chiqish: s; q; q ta l r x y (0-indeks, o‘ng chegara kirmaydi) → YES/NO tenglik
# Murakkablik: O(n+q) vaqt, O(n) xotira (ehtimoliy javob)
# 2^61−1 varianti alohida yozilishi kerak; bu kod faqat ikki modul.
import sys
from collections import deque, Counter
from bisect import bisect_left

# Ikki modul: tasodifiy kolliziya xavfini kamaytiradi, lekin nolga tushirmaydi.
MODS=(1000000007,1000000009); B=911382323

def build(s):
    # Prefiks hash va darajalar, O(n).
    hs=[]; ps=[]
    for mod in MODS:
        h=[0]; p=[1]
        for c in s:
            h.append((h[-1]*B+ord(c))%mod); p.append(p[-1]*B%mod)
        hs.append(h); ps.append(p)
    return hs,ps

def get(h,p,l,r):
    # [l,r) uchun normallashtirilgan hash, O(1).
    return tuple((h[i][r]-h[i][l]*p[i][r-l])%mod for i,mod in enumerate(MODS))

def solve(a):
    h,p=build(a[0]); out=[]
    for line in a[2:2+int(a[1])]:
        l,r,x,y=map(int,line.split())
        out.append('YES' if r-l==y-x and get(h,p,l,r)==get(h,p,x,y) else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
