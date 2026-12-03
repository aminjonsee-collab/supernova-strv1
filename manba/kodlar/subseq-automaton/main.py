# Qism ketma-ketlik avtomati
# Kirish/chiqish: s; q; q namuna → har biri s ning qism ketma-ketligimi? YES/NO
# Murakkablik: O(26n+L) vaqt, O(26n) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0];n=len(s);go=[None]*(n+1);go[n]=[-1]*26
    for i in range(n-1,-1,-1):go[i]=go[i+1].copy();go[i][ord(s[i])-97]=i+1
    out=[]
    for p in a[2:2+int(a[1])]:
        v=0
        for c in p:
            v=go[v][ord(c)-97]
            if v<0:break
        out.append('YES' if v>=0 else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
