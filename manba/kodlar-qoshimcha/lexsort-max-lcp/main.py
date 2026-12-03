# Kirish: q ta so‘z; chiqish: maksimal juft LCP.
# Vaqt O(q L log q + S), xotira O(S+q).
def solve(a):
    q = int(a[0])
    words = sorted(a[1:q+1])
    best = 0
    for i in range(1, q):
        x, y = words[i-1], words[i]
        j = 0
        # Birinchi farq yoki qisqaroq so‘z tugashi bilan to‘xtaymiz.
        while j < min(len(x), len(y)) and x[j] == y[j]:
            j += 1
        best = max(best, j)
    return str(best)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
