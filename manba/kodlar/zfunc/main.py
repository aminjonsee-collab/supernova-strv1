# Z-funksiya
# Kirish/chiqish: 1 satr → Z massivi (Z[0]=0)
# Murakkablik: O(n) vaqt, O(n) xotira
# 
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

def solve(a): return ' '.join(map(str,zfunc(a[0])))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
