# Taqiqlangan namunasiz ikkilik satrlar
# Kirish/chiqish: p (a,b; bo‘sh emas); n → uzunligi n bo‘lgan mosliksiz satrlar soni mod 10^9+7
# Murakkablik: O(nm+m) vaqt, O(m) xotira
import sys
def solve(a):
    p=a[0]; n=int(a[1]);m=len(p);MOD=10**9+7;pi=[0]*m
    for i in range(1,m):
        j=pi[i-1]
        while j and p[i]!=p[j]: j=pi[j-1]
        if p[i]==p[j]: j+=1
        pi[i]=j
    go=[[0]*2 for _ in range(m)]
    for j in range(m):
        for c in range(2):
            if p[j]==chr(97+c): go[j][c]=j+1
            elif j: go[j][c]=go[pi[j-1]][c]
    dp=[1]+[0]*(m-1)
    for _ in range(n):
        nxt=[0]*m
        for j in range(m):
            for v in go[j]:
                if v<m: nxt[v]=(nxt[v]+dp[j])%MOD # Qabul holatini tashlaymiz.
        dp=nxt
    return str(sum(dp)%MOD)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
