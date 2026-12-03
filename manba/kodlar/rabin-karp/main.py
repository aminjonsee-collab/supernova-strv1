# Rabin–Karp
# Kirish/chiqish: matn; namuna (bo‘sh emas) → moslik indekslari
# Murakkablik: O(n+m) hash va O(km) aniq tasdiqlash, O(n+m+k) xotira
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
    s,p=a; h,pw=build(s); g,q=build(p); m=len(p); target=get(g,q,0,m); ans=[]
    for i in range(len(s)-m+1):
        # Hash mos bo‘lsa ham asl satrni tekshirib, kolliziya ta’sirini yo‘qotamiz.
        if get(h,pw,i,i+m)==target and s.startswith(p,i): ans.append(str(i))
    return ' '.join(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
