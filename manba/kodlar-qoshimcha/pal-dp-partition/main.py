# Minimal palindromik bo‘laklar
# Kirish/chiqish: Bir qator a–z satr → palindromik bo‘laklarning minimal soni; bo‘sh satrga 0.
# Murakkablik: O(n²) vaqt, O(n) yordamchi xotira
import sys

# solve: qatorlar ro‘yxatini qabul qiladi, javobni satr qilib qaytaradi.
def solve(a):
    s = a[0]
    n = len(s)
    # dp[r]: s[:r] uchun minimal bo‘laklar. Bir harf doim palindrom.
    dp = list(range(n+1))
    # Markazlar tartibida barcha palindrom intervallarni hosil qilamiz.
    for c in range(2*n-1):
        l, r = c//2, (c+1)//2
        while l >= 0 and r < n and s[l] == s[r]:
            # dp[l] yakuniy: s[:l] ichidagi markazlarning barchasi avval ko‘rilgan.
            dp[r+1] = min(dp[r+1], dp[l]+1)
            l -= 1
            r += 1
    return str(dp[n])

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
