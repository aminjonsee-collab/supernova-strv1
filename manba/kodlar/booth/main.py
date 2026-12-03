# Booth: minimal siklik siljish
# Kirish/chiqish: 1 satr → leksikografik eng kichik siklik siljish
# Murakkablik: O(n) vaqt, O(n) xotira
# Ikki nomzodli chiziqli minimal rotatsiya varianti; klassik failure-jadvalli Booth shakli emas.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0];n=len(s)
    if not n:return ''
    t=s+s;i=0;j=1;k=0
    while i<n and j<n and k<n:
        if t[i+k]==t[j+k]: k+=1;continue
        # Yutqazgan nomzod va u bilan mos kelgan k ta pozitsiyani tashlaymiz.
        if t[i+k]>t[j+k]: i+=k+1
        else: j+=k+1
        if i==j:j+=1
        k=0
    p=min(i,j);return t[p:p+n]

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
