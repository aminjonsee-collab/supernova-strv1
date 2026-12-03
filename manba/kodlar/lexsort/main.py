# Leksikografik saralash
# Kirish/chiqish: q; q satr → tartiblangan satrlar
# Murakkablik: O(q L log q) vaqt, O(qL) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    # Python satrlarni leksikografik tartibda taqqoslaydi.
    return '\n'.join(sorted(a[1:1+int(a[0])]))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
