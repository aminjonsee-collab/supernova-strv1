# Kasai va Sparse Table: suffiks LCP so‘rovlari
# Kirish/chiqish: s; q; q ta i j (0-indeks) → LCP uzunligi
# Murakkablik: O(n log² n+q) vaqt, O(n log n) xotira
# 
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
    s=a[0];n=len(s);sa=suffix_array(s); rank=[0]*n
    for j,i in enumerate(sa):rank[i]=j
    st=[lcp_array(s,sa)];k=1
    while 2*k<=n-1:
        p=st[-1];st.append([min(p[i],p[i+k]) for i in range(n-2*k)]);k*=2
    out=[]
    for line in a[2:2+int(a[1])]:
        i,j=map(int,line.split())
        if i==j: out.append(str(n-i));continue
        l,r=sorted((rank[i],rank[j])); k=(r-l).bit_length()-1
        out.append(str(min(st[k][l],st[k][r-(1<<k)])))
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
