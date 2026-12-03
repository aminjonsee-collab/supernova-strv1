# Palindrom uzunligi × uchrashlar soni maksimumi
# Kirish/chiqish: Bir qator a–z satr → barcha turli palindromlar orasida max(uzunlik × uchrashlar). Bo‘sh satrga 0.
# Murakkablik: O(n) vaqt va O(n) xotira (qat’iy 26 belgili alifbo)
import sys

# solve: qatorlar ro‘yxatini qabul qiladi, javobni satr qilib qaytaradi.
def solve(a):
    s = a[0]
    length, link, occ, go = [-1, 0], [0, 0], [0, 0], [{}, {}]
    last = 1
    for i, c in enumerate(s):
        v = last
        while i-1-length[v] < 0 or s[i-1-length[v]] != c:
            v = link[v]
        if c not in go[v]:
            u = len(length)
            go[v][c] = u
            length.append(length[v]+2)
            link.append(1)
            occ.append(0)
            go.append({})
            if length[u] > 1:
                w = link[v]
                while i-1-length[w] < 0 or s[i-1-length[w]] != c:
                    w = link[w]
                link[u] = go[w][c]
        last = go[v][c]
        # Faqat eng uzun palindromik suffiksni belgilaymiz.
        occ[last] += 1
    best = 0
    # Havola har doim oldin yaratilgan tugunga boradi.
    for v in range(len(length)-1, 1, -1):
        best = max(best, length[v]*occ[v])
        occ[link[v]] += occ[v]
    return str(best)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
