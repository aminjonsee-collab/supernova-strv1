# Kirish: satr va q ta [l,r),c so‘rovi; chiqish: chastotalar.
# O(26n+q) vaqt, O(26n) jadval va O(q) chiqish.
def solve(a):
    s, q = a[0], int(a[1])
    pref = [[0] * 26]
    for c in s:
        # TUZOQ: har qator mustaqil nusxa bo‘lishi shart.
        row = pref[-1].copy()
        row[ord(c) - 97] += 1
        pref.append(row)
    out = []
    for line in a[2:2+q]:
        l, r, c = line.split()
        k = ord(c) - 97
        out.append(str(pref[int(r)][k] - pref[int(l)][k]))
    return '\n'.join(out)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
