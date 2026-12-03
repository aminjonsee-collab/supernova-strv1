# Palindrom DP: eng uzun palindromik qism ketma-ketlik
# Kirish/chiqish: 1 satr → maksimal uzunlik
# Murakkablik: O(n²) vaqt, O(n) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0]; n=len(s); d=[0]*n
    for i in range(n-1,-1,-1):
        prev=0; d[i]=1
        for j in range(i+1,n):
            old=d[j]  # old = DP[i+1][j], prev = DP[i+1][j-1].
            d[j]=prev+2 if s[i]==s[j] else max(d[j],d[j-1])
            prev=old
    return str(d[-1] if n else 0)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
