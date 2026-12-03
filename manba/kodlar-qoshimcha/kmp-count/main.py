# KMP: mosliklar soni
# Kirish/chiqish: s; p (bo‘sh emas) → mosliklar soni
# Murakkablik: O(n+m) vaqt, O(m) yordamchi xotira
import sys
def solve(a):
    s,p=a; m=len(p); pi=[0]*m
    for i in range(1,m):
        j=pi[i-1]
        while j and p[i]!=p[j]: j=pi[j-1]
        if p[i]==p[j]: j+=1
        pi[i]=j
    j=ans=0
    for c in s:
        while j and c!=p[j]: j=pi[j-1]
        if c==p[j]: j+=1
        if j==m:
            ans+=1; j=pi[j-1] # Ustma-ust moslik saqlanadi.
    return str(ans)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
