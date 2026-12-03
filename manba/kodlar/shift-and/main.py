# Shift-And
# Kirish/chiqish: matn; namuna (1..63 belgi) → moslik indekslari
# Murakkablik: O(n+m) vaqt, O(26+k) xotira (m≤63)
# Java long uchun namuna 63 belgidan oshmasin; uzun namuna uchun ko‘p so‘zli bitset alohida variant.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s,p=a; mask=[0]*26
    for i,c in enumerate(p): mask[ord(c)-97]|=1<<i
    state=0; end=1<<(len(p)-1); out=[]
    for i,c in enumerate(s):
        # Bit k = namunaning k+1 uzunlikdagi prefiksi shu joyda tugaydi.
        state=((state<<1)|1)&mask[ord(c)-97]
        if state&end: out.append(str(i-len(p)+1))
    return ' '.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
