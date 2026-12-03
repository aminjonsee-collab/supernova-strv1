# Trie — aniq so‘z chastotasi
# Kirish/chiqish: n q; n so‘z; q so‘rov (a–z) → aniq so‘zning takrorlari
# O(L+Q) vaqt, O(L) xotira (qat’iy alifbo)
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
    go, end = build(a[1:n+1])
    out = []
    for s in a[n+1:n+1+q]:
        v = walk(go, s)
        # TUZOQ: prefiks mavjudligi terminal ekanini anglatmaydi.
        out.append(str(end[v] if v >= 0 else 0))
    return '\n'.join(out)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
