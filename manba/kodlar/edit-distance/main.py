# Edit distance: ikki qatorli DP
# Kirish/chiqish: ikki satr → Levenshtein masofasi
# Murakkablik: O(nm) vaqt, O(min(n,m)) yordamchi xotira
# Masofani hisoblaydi, amallar yo‘lini Hirschberg usulida tiklash hali yo‘q.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,t=a
    if len(t)>len(s):s,t=t,s
    d=list(range(len(t)+1))
    for i,c in enumerate(s,1):
        e=[i]+[0]*len(t)
        for j,x in enumerate(t,1):e[j]=min(d[j]+1,e[j-1]+1,d[j-1]+(c!=x))
        d=e
    return str(d[-1])

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
