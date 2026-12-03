# Turli qism ketma-ketliklar soni
# Kirish/chiqish: 1 satr → turli bo‘sh bo‘lmagan qism ketma-ketliklar soni mod 1e9+7
# Murakkablik: O(n) vaqt, O(26) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    mod=1000000007;d=1;last=[0]*26
    for c in a[0]:
        k=ord(c)-97;old=d
        # Yangi belgi bilan tugaydigan oldingi takrorlar sonini ayiramiz.
        d=(2*d-last[k])%mod;last[k]=old
    return str((d-1)%mod)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
