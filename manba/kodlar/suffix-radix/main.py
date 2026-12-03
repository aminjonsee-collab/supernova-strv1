# Suffiks massiv: counting sort bilan ikkilantirish
# Kirish/chiqish: 1 satr → suffiks indekslari
# Murakkablik: O(n log n) vaqt, O(n) xotira
# NUL sentinel kirishda bo‘lmasligi kerak; boshlang‘ich saralash O(n log n).
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    # Eng kichik noyob sentinel qo‘shib, siklik siljishlarni saralaymiz.
    s=a[0]+'\0'; n=len(s); p=sorted(range(n),key=lambda i:s[i]); c=[0]*n
    for i in range(1,n): c[p[i]]=c[p[i-1]]+(s[p[i]]!=s[p[i-1]])
    k=1
    while k<n:
        shifted=[(i-k)%n for i in p]; cnt=[0]*n
        for i in shifted: cnt[c[i]]+=1
        pos=[0]*n
        for i in range(1,n): pos[i]=pos[i-1]+cnt[i-1]
        for i in shifted: p[pos[c[i]]]=i;pos[c[i]]+=1
        nc=[0]*n
        for j in range(1,n):
            x,y=p[j],p[j-1];nc[x]=nc[y]+((c[x],c[(x+k)%n])!=(c[y],c[(y+k)%n]))
        c=nc;k*=2
        if c[p[-1]]==n-1: break
    return ' '.join(map(str,p[1:]))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
