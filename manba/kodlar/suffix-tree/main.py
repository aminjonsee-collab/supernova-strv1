# Siqilgan suffiks daraxti: SA va LCP orqali
# Kirish/chiqish: 1 satr → sentinel qo‘shilgan siqilgan suffiks daraxti qirralari soni
# Murakkablik: O(n log² n) vaqt, O(n) xotira
# Ukkonen onlayn algoritmi emas; SA/LCP asosidagi konseptual siqilgan daraxt. Sentinel $ kirishda bo‘lmaydi.
import sys
from collections import deque, Counter
from bisect import bisect_left

def suffix_array(s):
    # Ikkilantirish: rank uzunligi k bo‘lgan prefiks tartibini ifodalaydi.
    n=len(s); sa=list(range(n)); rank=[ord(c) for c in s]; k=1
    while k<n:
        sa.sort(key=lambda i:(rank[i],rank[i+k] if i+k<n else -1))
        nr=[0]*n
        for j in range(1,n):
            i,h=sa[j],sa[j-1]
            nr[i]=nr[h]+((rank[i],rank[i+k] if i+k<n else -1)!=(rank[h],rank[h+k] if h+k<n else -1))
        rank=nr
        if rank[sa[-1]]==n-1: break
        k*=2
    return sa

def lcp_array(s,sa):
    # Kasai: oldingi mos uzunlikdan ko‘pi bilan bir belgi yo‘qoladi. O(n).
    n=len(s); rank=[0]*n; lcp=[0]*max(0,n-1); h=0
    for j,i in enumerate(sa): rank[i]=j
    for i in range(n):
        j=rank[i]
        if j==n-1: h=0;continue
        k=sa[j+1]
        while i+h<n and k+h<n and s[i+h]==s[k+h]: h+=1
        lcp[j]=h; h=max(0,h-1)
    return lcp

def solve(a):
    s=a[0]+'$';sa=suffix_array(s);lcp=lcp_array(s,sa);depth=[0];parent=[-1];last=[-1];stack=[0]
    for i,start in enumerate(sa):
        d=lcp[i-1] if i else 0
        while depth[stack[-1]]>d:stack.pop()
        v=stack[-1]
        if depth[v]<d:
            # Oldingi oxirgi farzandni yangi ichki tugunga ko‘chiramiz.
            child=last[v];u=len(depth);depth.append(d);parent.append(v);last.append(child);parent[child]=u;last[v]=u;stack.append(u);v=u
        u=len(depth);depth.append(len(s)-start);parent.append(v);last.append(-1);last[v]=u;stack.append(u)
    return str(len(depth)-1)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
