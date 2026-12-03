# Hash orqali palindrom so‘rovlari
# Kirish/chiqish: s; q; q ta l r → [l,r) palindrommi? YES/NO
# Murakkablik: O(n+q) vaqt, O(n) xotira (ehtimoliy)
# 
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
    s=a[0]; n=len(s); h,p=build(s); g,t=build(s[::-1]); out=[]
    for line in a[2:2+int(a[1])]:
        l,r=map(int,line.split())
        # Teskari satrda [l,r) -> [n-r,n-l).
        out.append('YES' if get(h,p,l,r)==get(g,t,n-r,n-l) else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
