# Klassik Booth — failure jadvali
# Kirish: kichik lotin harflari satri. Chiqish: minimal siklik siljish.
# O(n) vaqt, O(n) xotira
import sys

def solve(a):
    s = a[0]
    n = len(s)
    if n == 0:
        return ''
    t = s + s
    f = [-1] * (2*n)
    k = 0  # Eng yaxshi joriy boshlanish.
    for j in range(1, 2*n):
        i = f[j-k-1]  # Xos chegaraning oxirgi indeksi.
        while i != -1 and t[j] != t[k+i+1]:
            if t[j] < t[k+i+1]:
                k = j-i-1  # Kichikroq nomzod topildi.
            i = f[i]  # Qisqaroq chegaraga qaytamiz.
        if t[j] != t[k+i+1]:
            if t[j] < t[k+i+1]:
                k = j
            f[j-k] = -1
        else:
            f[j-k] = i+1
        # TUZOQ: j-k>=n yoki j-k>n bo'yicha erta chiqmaymiz.
    return t[k:k+n]

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines() or ['']))
