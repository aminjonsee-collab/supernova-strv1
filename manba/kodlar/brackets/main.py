# Qavslar ketma-ketligi
# Kirish/chiqish: 1 satr (faqat ()[]{}) → YES yoki NO
# Murakkablik: O(n) vaqt, O(n) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    stack=[]; pair={')':'(',']':'[','}':'{'}
    for c in a[0]:
        if c in '([{': stack.append(c)
        # TUZOQ: bo‘sh stekdan pop qilish mumkin emas.
        elif not stack or stack.pop()!=pair[c]: return 'NO'
    return 'NO' if stack else 'YES'

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
