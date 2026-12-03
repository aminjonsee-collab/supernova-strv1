# Aho–Corasick — birinchi uchrash
# Kirish/chiqish: matn; q; q bo‘sh bo‘lmagan namuna → birinchi boshlanish indeksi (0-based), yo‘q bo‘lsa −1
# O(26L+n+q) vaqt, O(26L+q) xotira
import sys
from collections import deque

def automaton(patterns):
    # Trie, failure va to‘liq o‘tishlar. O(26L).
    go=[[0]*26]; fail=[0]; ends=[]
    for p in patterns:
        v=0
        for ch in p:
            c=ord(ch)-97
            if not go[v][c]: go[v][c]=len(go);go.append([0]*26);fail.append(0)
            v=go[v][c]
        ends.append(v)
    q=deque(v for v in go[0] if v); order=[]
    while q:
        v=q.popleft();order.append(v)
        for c in range(26):
            u=go[v][c]
            if u: fail[u]=go[fail[v]][c];q.append(u)
            else: go[v][c]=go[fail[v]][c]
    return go,fail,ends,order

# Kirish: stdin qatorlari; chiqish: javob satri. Murakkablik yuqorida.
def solve(a):
    s = a[0]
    ps = a[2:2+int(a[1])]
    go, fail, ends, order = automaton(ps)
    inf = len(s)+1
    first = [inf]*len(go)
    v = 0
    for i,c in enumerate(s):
        v = go[v][ord(c)-97]
        first[v] = min(first[v], i)
    # Failure daraxtidagi avlodning erta tugashi ota uchun ham moslik.
    for v in reversed(order):
        first[fail[v]] = min(first[fail[v]], first[v])
    return '\n'.join(str(first[v]-len(p)+1 if first[v]!=inf else -1) for p,v in zip(ps,ends))

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
