# Kirish: s, k; chiqish: ko‘pi bilan k turli harfli intervallar soni.
# O(n) vaqt, O(26) yordamchi xotira.
def solve(a):
    s, k = a[0], int(a[1])
    cnt = [0] * 26
    l = distinct = ans = 0
    for r, c in enumerate(s):
        x = ord(c) - 97
        if cnt[x] == 0:
            distinct += 1
        cnt[x] += 1
        while distinct > k:
            y = ord(s[l]) - 97
            cnt[y] -= 1
            if cnt[y] == 0:
                distinct -= 1
            l += 1
        # Barcha l..r boshlanishlari aynan shu r da tugaydi.
        ans += r - l + 1
    return str(ans)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
