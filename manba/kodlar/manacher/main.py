# Manacher
# Kirish/chiqish: 1 satr → barcha palindromik qism satrlar soni
# Murakkablik: O(n) vaqt, O(n) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0]; n=len(s); ans=0
    for even in (0,1):
        d=[0]*n; l=0; r=-1
        for i in range(n):
            # Ko‘zgu radiusidan foydalanamiz; juft markaz i-1 va i orasida.
            k=(1-even) if i>r else min(d[l+r-i+even],r-i+1)
            while i-k-even>=0 and i+k<n and s[i-k-even]==s[i+k]: k+=1
            d[i]=k; ans+=k
            if i+k-1>r: l,r=i-k+1-even,i+k-1
    return str(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
