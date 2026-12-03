# Markazdan kengaytirish
# Kirish/chiqish: 1 satr → palindromik qism satrlar soni (takrorlar bilan)
# Murakkablik: O(n²) vaqt, O(1) yordamchi xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0]; ans=0
    # 2n-1 markaz: juft va toq uzunlikdagi palindromlar.
    for c in range(2*len(s)-1):
        l=c//2; r=(c+1)//2
        while l>=0 and r<len(s) and s[l]==s[r]:
            ans+=1; l-=1; r+=1
    return str(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
