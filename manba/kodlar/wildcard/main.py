# Wildcard DP
# Kirish/chiqish: matn; namuna (? bitta, * istalgan uzunlik) → YES/NO
# Murakkablik: O(nm) vaqt, O(m) xotira
# Regex semantikasi boshqa; regex-dp alohida dastur.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,p=a;m=len(p);d=[False]*(m+1);d[0]=True
    for j in range(1,m+1):d[j]=d[j-1] and p[j-1]=='*'
    for c in s:
        e=[False]*(m+1)
        for j,x in enumerate(p,1):e[j]=(e[j-1] or d[j]) if x=='*' else d[j-1] and (x=='?' or x==c)
        d=e
    return 'YES' if d[m] else 'NO'

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
