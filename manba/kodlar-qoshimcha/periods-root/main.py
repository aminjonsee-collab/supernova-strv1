# Eng kichik to‘liq takrorlanadigan blok
# Kirish/chiqish: s (bo‘sh emas) → blok uzunligi va blok
# Murakkablik: O(n) vaqt va xotira
import sys
def solve(a):
    s=a[0]; n=len(s); pi=[0]*n
    for i in range(1,n):
        j=pi[i-1]
        while j and s[i]!=s[j]: j=pi[j-1]
        if s[i]==s[j]: j+=1
        pi[i]=j
    p=n-pi[-1]
    # TUZOQ: davr uzunligi n ni bo‘lishi shart emas; to‘liq blokda shart.
    if n%p: p=n
    return str(p)+' '+s[:p]

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
