# Kirish: n juft; chiqish: Catalan soni mod M.
# O(n^2) vaqt, O(n) xotira.
def solve(a):
    n = int(a[0])
    mod = 10**9 + 7
    dp = [0] * (n + 1)
    dp[0] = 1  # Bo‘sh satr bitta variant.
    for t in range(1, n + 1):
        for i in range(t):
            dp[t] = (dp[t] + dp[i] * dp[t-1-i]) % mod
    return str(dp[n])

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
