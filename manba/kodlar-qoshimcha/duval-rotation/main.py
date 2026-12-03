# Duval bilan minimal siklik siljish
# Kirish: kichik lotin harflari satri. Chiqish: minimal siklik siljish.
# O(n) vaqt, O(n) xotira (ikki nusxa)
import sys

def solve(a):
    s = a[0]
    n = len(s)
    t = s+s
    i = ans = 0
    while i < n:
        ans = i
        j, k = i+1, i
        while j < 2*n and t[k] <= t[j]:
            if t[k] < t[j]:
                k = i  # Qat'iy kichik prefiks yangi asos bo'ladi.
            else:
                k += 1
            j += 1
        d = j-k  # Takrorlanayotgan Lyndon blok uzunligi.
        while i <= k:
            i += d
    return t[ans:ans+n]

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines() or ['']))
