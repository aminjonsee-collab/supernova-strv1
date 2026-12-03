# Trie — mustaqil tokenlar uchun Grundy
# Kirish/chiqish: n q; n so‘z; q mavjud prefiks (bo‘sh qator = ildiz); bitta tokenni bitta qirra bo‘ylab siljitish → WIN/LOSE
# O(26L+Q) vaqt, O(L) xotira
import sys
from collections import deque

def build(words):
    # Har qirra bitta harf; terminal soni takroriy so‘zlarni saqlaydi.
    go, end = [{}], [0]
    for s in words:
        v = 0
        for c in s:
            if c not in go[v]:
                go[v][c] = len(go)
                go.append({})
                end.append(0)
            v = go[v][c]
        end[v] += 1
    return go, end

def walk(go, s):
    # O(|s|): ildizdan yo‘lni tekshiramiz.
    v = 0
    for c in s:
        if c not in go[v]: return -1
        v = go[v][c]
    return v

# Kirish: stdin qatorlari; chiqish: javob satri. Murakkablik yuqorida.
def solve(a):
    n, q = map(int, a[0].split())
    go, _ = build(a[1:n+1])
    g = [0]*len(go)
    # Farzandlar keyin yaratilgan; teskari indeksda ular tayyor.
    for v in range(len(go)-1, -1, -1):
        used = {g[u] for u in go[v].values()}
        while g[v] in used: g[v] += 1
    ans = 0
    for s in a[n+1:n+1+q]:
        v = walk(go, s)
        ans ^= g[v]  # Mustaqil o‘yinlar yig‘indisi XOR bilan baholanadi.
    return 'WIN' if ans else 'LOSE' 

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
