# Belgilar va Unicode
# Kirish/chiqish: 1 satr → Unicode kod nuqtalari (o‘nlik)
# Murakkablik: O(n) vaqt, O(n) xotira
# Faqat bu dastur to‘liq Unicode kod nuqtalari bilan; qolganlari kichik lotin ASCII alifbosiga mo‘ljallangan.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    # ord Unicode kod nuqtasini beradi, bayt qiymatini emas.
    return ' '.join(str(ord(c)) for c in a[0])

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
