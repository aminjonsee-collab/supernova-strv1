# Tez kiritish va chiqarish
# Kirish/chiqish: 1-qator q; keyingi q satr → har birining uzunligi
# Murakkablik: O(N) vaqt (N jami belgi), O(N) xotira (kirish va chiqish)
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    q = int(a[0])
    # Har javobni alohida print qilish o‘rniga bitta chiqishga yig‘amiz.
    return '\n'.join(str(len(s)) for s in a[1:q+1])

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
