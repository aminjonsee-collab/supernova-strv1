# Satr va StringBuilder
# Kirish/chiqish: 1 satr → teskari satr
# Murakkablik: O(n) vaqt, O(n) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    # Ro‘yxatga yig‘ish takroriy konkatenatsiyadagi kvadratik xavfni yo‘qotadi.
    s = a[0]
    out = []
    for i in range(len(s)-1, -1, -1):
        out.append(s[i])
    return ''.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
