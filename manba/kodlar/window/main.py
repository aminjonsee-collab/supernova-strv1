# Ikki ko‘rsatkich: takrorsiz eng uzun qism satr
# Kirish/chiqish: 1 satr → maksimal uzunlik
# Murakkablik: O(n) vaqt, O(26) yordamchi xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    last = [-1]*26
    l = best = 0
    for r,c in enumerate(a[0]):
        k = ord(c)-97
        # Eski takror oynadan tashqarida bo‘lsa, l orqaga ketmasin.
        l = max(l,last[k]+1)
        last[k] = r
        best = max(best,r-l+1)
    return str(best)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
