# Prefiks sanash: anagramma oynalari
# Kirish/chiqish: matn; namuna → anagramma oynalari soni (namuna bo‘sh emas)
# Murakkablik: O(n+m) vaqt, O(26) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,p=a; m=len(p)
    d=[0]*26
    for c in p: d[ord(c)-97]-=1
    ans=0
    for i,c in enumerate(s):
        d[ord(c)-97]+=1
        if i>=m: d[ord(s[i-m])-97]-=1
        # 26 o‘zgarmas: barcha farqlar nol bo‘lsa multiset teng.
        if i+1>=m and not any(d): ans+=1
    return str(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
