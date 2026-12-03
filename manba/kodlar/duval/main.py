# Duval: Lyndon faktorizatsiyasi
# Kirish/chiqish: 1 satr → Lyndon faktorlar bo‘shliq bilan
# Murakkablik: O(n) vaqt, O(n) chiqish xotirasi
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0];n=len(s);i=0;out=[]
    while i<n:
        j=i+1;k=i
        while j<n and s[k]<=s[j]:
            if s[k]<s[j]:k=i
            else:k+=1
            j+=1
        # j-k — navbatdagi Lyndon faktor uzunligi.
        d=j-k
        while i<=k:out.append(s[i:i+d]);i+=d
    return ' '.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
