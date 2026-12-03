# Sodda qidiruv
# Kirish/chiqish: matn; namuna (bo‘sh emas) → mosliklarning 0-indekslari
# Murakkablik: O(nm) vaqt, O(k) natija xotirasi
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,p=a; ans=[]
    for i in range(len(s)-len(p)+1):
        j=0
        while j<len(p) and s[i+j]==p[j]: j+=1
        if j==len(p): ans.append(str(i))
    return ' '.join(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
