# Prefiks funksiya
# Kirish/chiqish: 1 satr → pi massivi
# Murakkablik: O(n) vaqt, O(n) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def prefix(s):
    # pi[i] — s[:i+1] ning eng uzun xos chegara uzunligi. O(n).
    pi=[0]*len(s)
    for i in range(1,len(s)):
        j=pi[i-1]
        while j>0 and s[i]!=s[j]:
            j=pi[j-1]  # Oldingi chegaraning chegarasiga qaytamiz.
        if s[i]==s[j]: j+=1
        pi[i]=j
    return pi

def solve(a): return ' '.join(map(str,prefix(a[0])))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
