# Rekursiv tushish: arifmetik ifoda
# Kirish/chiqish: 1 to‘g‘ri ifoda, 0..9 raqamlari, + - * va qavslar → mod 1e9+7 natija
# Murakkablik: O(n) vaqt, O(h) stek xotirasi
# Faqat to‘g‘ri ifodalar, bir xonali sonlar; unary minus va xato sintaksisni aniqlash yo‘q.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0].replace(' ','');i=0;mod=1000000007
    def atom():
        nonlocal i
        if s[i]=='(':
            i+=1;v=expr();i+=1;return v
        v=int(s[i]);i+=1;return v
    def term():
        nonlocal i
        v=atom()
        while i<len(s) and s[i]=='*':i+=1;v=v*atom()%mod
        return v
    def expr():
        nonlocal i
        v=term()
        while i<len(s) and s[i] in '+-':
            c=s[i];i+=1;x=term();v=(v+x if c=='+' else v-x)%mod
        return v
    return str(expr())

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
