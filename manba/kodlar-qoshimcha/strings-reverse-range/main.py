# Kirish: s, [l,r); chiqish: o‘zgargan satr.
# O(n) vaqt va xotira (nusxa va yakuniy satr bilan).
def solve(a):
    arr = list(a[0])
    l, r = map(int, a[1].split())
    r -= 1  # TUZOQ: r avval intervalga kirmaydi.
    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1
        r -= 1
    return ''.join(arr)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
