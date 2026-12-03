# Suffiks massiv — k-chi turli qism satr
# Kirish/chiqish: s; k (1-based) → qism satr yoki NONE
# Murakkablik: O(n log² n) vaqt, O(n) xotira
import sys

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

# Har suffiksning faqat yangi prefikslari leksikografik blok hosil qiladi.
def solve(a):
    s, k = a[0], int(a[1])
    sa = suffix_array(s)
    lcp = lcp_array(s, sa)
    if k <= 0:
        return 'NONE'
    for r, i in enumerate(sa):
        h = lcp[r-1] if r else 0
        block = len(s) - i - h
        if k <= block:
            # TUZOQ: k bir asosli, h esa uzunlik.
            return s[i:i+h+k]
        k -= block
    return 'NONE'

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
