# Regex DP: nuqta va yulduz
# Kirish/chiqish: matn; to‘g‘ri regex (. bitta, x* oldingi atom takrori) → YES/NO
# Murakkablik: O(nm) vaqt, O(m) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,p=a;m=len(p);d=[False]*(m+1);d[0]=True
    for j in range(2,m+1):
        if p[j-1]=='*':d[j]=d[j-2]
    for c in s:
        e=[False]*(m+1)
        for j,x in enumerate(p,1):
            if x=='*':e[j]=e[j-2] or (d[j] and p[j-2] in (c,'.'))
            else:e[j]=d[j-1] and x in (c,'.')
        d=e
    return 'YES' if d[m] else 'NO'

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
