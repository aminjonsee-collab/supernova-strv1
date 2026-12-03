# Eng uzun palindromni markazdan topish
# Kirish/chiqish: Bir qator a–z satr → eng uzun palindrom; tenglikda eng chapdagisi. Bo‘sh satrga bo‘sh javob.
# Murakkablik: O(n²) vaqt, O(1) yordamchi xotira (javobdan tashqari)
import sys

# solve: qatorlar ro‘yxatini qabul qiladi, javobni satr qilib qaytaradi.
def solve(a):
    s = a[0]
    start = size = 0
    # Har bir toq yoki juft markaz aynan bir marta ko‘riladi.
    for c in range(2 * len(s) - 1):
        l, r = c // 2, (c + 1) // 2
        while l >= 0 and r < len(s) and s[l] == s[r]:
            k = r - l + 1
            # Teng uzunlikda chapdagi intervalni saqlaymiz.
            if k > size or (k == size and l < start):
                start, size = l, k
            l -= 1
            r += 1
    return s[start:start + size]

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
