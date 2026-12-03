# Palindromik daraxt (Eertree)
# Kirish/chiqish: 1 satr → turli palindromlar soni
# Murakkablik: O(n) vaqt va O(n) xotira (26 belgili alifbo)
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0]; length=[-1,0]; link=[0,0]; go=[{},{}]; last=1
    for i,c in enumerate(s):
        v=last
        # -1 uzunlikdagi ildiz har qanday belgini qabul qiladi.
        while i-1-length[v]<0 or s[i-1-length[v]]!=c: v=link[v]
        if c not in go[v]:
            u=len(length); length.append(length[v]+2); link.append(1); go.append({}); go[v][c]=u
            if length[u]>1:
                w=link[v]
                while i-1-length[w]<0 or s[i-1-length[w]]!=c: w=link[w]
                link[u]=go[w][c]
        last=go[v][c]
    return str(len(length)-2)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
