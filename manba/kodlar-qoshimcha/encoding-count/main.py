# Kirish: a–z satri; chiqish: 26 ta chastota.
# Vaqt O(n), yordamchi xotira O(26).
def solve(a):
    cnt = [0] * 26
    for c in a[0]:
        # ASCII dagi uzluksiz harflarni zich indeksga aylantiramiz.
        cnt[ord(c) - ord('a')] += 1
    return ' '.join(map(str, cnt))

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
