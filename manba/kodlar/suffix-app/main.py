# Suffiks massiv: turli qism satrlar
# Kirish/chiqish: 1 satr → turli bo‘sh bo‘lmagan qism satrlar soni
# Murakkablik: O(n log² n) vaqt, O(n) xotira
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
    s=a[0]; n=len(s);sa=suffix_array(s)
    # Har suffiks oldingi suffiks bilan umumiy LCP uzunligicha yangi qism satr bermaydi.
    return str(n*(n+1)//2-sum(lcp_array(s,sa)))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
