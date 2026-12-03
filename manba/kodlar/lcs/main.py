# LCS va yo‘lni tiklash
# Kirish/chiqish: ikki satr → LCS uzunligi; keyingi qator bir optimal LCS (tenglikda yuqoriga yurish)
# Murakkablik: O(nm) vaqt va xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,t=a;n=len(s);m=len(t);d=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):d[i][j]=d[i-1][j-1]+1 if s[i-1]==t[j-1] else max(d[i-1][j],d[i][j-1])
    i=n;j=m;out=[]
    while i and j:
        if s[i-1]==t[j-1]:out.append(s[i-1]);i-=1;j-=1
        elif d[i-1][j]>=d[i][j-1]:i-=1
        else:j-=1
    return str(d[n][m])+'\n'+''.join(reversed(out))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
