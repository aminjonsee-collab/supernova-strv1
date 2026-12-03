# Hash va binary search: LCP
# Kirish/chiqish: s; q; q ta i j → suffikslar LCP uzunligi
# Murakkablik: O(n+q log n) vaqt, O(n) xotira (ehtimoliy)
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
    s=a[0]; h,p=build(s); out=[]
    for line in a[2:2+int(a[1])]:
        i,j=map(int,line.split()); lo=0; hi=len(s)-max(i,j)+1
        # lo mos; hi tekshirilmagan yoki mumkin bo‘lmagan uzunlik.
        while hi-lo>1:
            m=(lo+hi)//2
            if get(h,p,i,i+m)==get(h,p,j,j+m): lo=m
            else: hi=m
        out.append(str(lo))
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
