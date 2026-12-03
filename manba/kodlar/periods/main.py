# Satr davrlari
# Kirish/chiqish: 1 bo‘sh bo‘lmagan satr → barcha davr uzunliklari (n ham davr)
# Murakkablik: O(n) vaqt, O(n) xotira
# Fine–Wilf teoremasi isboti va maxsus mashqi bu dasturda yo‘q.
import sys
from collections import deque, Counter
from bisect import bisect_left

def zfunc(s):
    # [l,r) — hozirgacha topilgan o‘ngdagi eng uzoq mos oyna. O(n).
    z=[0]*len(s); l=r=0
    for i in range(1,len(s)):
        if i<r: z[i]=min(r-i,z[i-l])
        while i+z[i]<len(s) and s[z[i]]==s[i+z[i]]: z[i]+=1
        if i+z[i]>r: l,r=i,i+z[i]
    return z

def solve(a):
    s=a[0]; n=len(s); z=zfunc(s)
    # Davr p bo‘lishi uchun s[p:] prefiks bilan to‘liq mos kelishi kerak.
    return ' '.join(str(p) for p in range(1,n+1) if p==n or z[p]==n-p)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
