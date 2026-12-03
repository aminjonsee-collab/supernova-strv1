# Manacher bilan aniq palindrom so‘rovlari
# Kirish/chiqish: s; q; q ta l r → [l,r) palindrom bo‘lsa YES, aks holda NO (0 ≤ l ≤ r ≤ n).
# Murakkablik: O(n+q) vaqt, O(n) yordamchi xotira
import sys

# solve: qatorlar ro‘yxatini qabul qiladi, javobni satr qilib qaytaradi.
def solve(a):
    s = a[0]
    n = len(s)
    radii = []
    # e=0: toq, e=1: juft markaz. [l,r] yopiq oyna.
    for e in (0, 1):
        d = [0] * n
        l, r = 0, -1
        for i in range(n):
            k = 1-e if i > r else min(d[l+r-i+e], r-i+1)
            while i-k-e >= 0 and i+k < n and s[i-k-e] == s[i+k]:
                k += 1
            d[i] = k
            if i+k-1 > r:
                l, r = i-k+1-e, i+k-1
        radii.append(d)
    out = []
    for line in a[2:2+int(a[1])]:
        l, r = map(int, line.split())
        k = r-l
        # TUZOQ: bo‘sh intervalda markaz massivdan tashqarida bo‘lishi mumkin.
        ok = k == 0 or radii[1-k%2][(l+r)//2] >= (k+1)//2
        out.append('YES' if ok else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
