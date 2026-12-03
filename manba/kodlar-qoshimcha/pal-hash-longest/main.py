# Hash va binary search orqali eng uzun palindrom
# Kirish/chiqish: Bir qator a–z satr → eng uzun palindrom; tenglikda chapdagisi. Ehtimoliy natija.
# Murakkablik: O(n log n) vaqt, O(n) yordamchi xotira
import sys

# solve: qatorlar ro‘yxatini qabul qiladi, javobni satr qilib qaytaradi.
def solve(a):
    s = a[0]
    n = len(s)
    mods = (1000000007, 1000000009)
    base = 911382323
    tables = []
    for m in mods:
        h, g, p = [0], [0], [1]
        for x, y in zip(s, reversed(s)):
            h.append((h[-1]*base+ord(x))%m)
            g.append((g[-1]*base+ord(y))%m)
            p.append(p[-1]*base%m)
        tables.append((m,h,g,p))
    # Har ikki yo‘nalishda bir xil uzunlikdagi hashlarni taqqoslaymiz.
    def pal(l,r):
        return all((h[r]-h[l]*p[r-l])%m == (g[n-l]-g[n-r]*p[r-l])%m for m,h,g,p in tables)
    start = size = 0
    for c in range(2*n-1):
        l,r = c//2,(c+1)//2
        lo,hi=0,min(l+1,n-r)+1
        # Haqiqiy radius monoton; hash kolliziyasi bu kafolatni buzishi mumkin.
        while hi-lo>1:
            k=(lo+hi)//2
            if pal(l-k+1,r+k): lo=k
            else: hi=k
        if lo:
            x,y=l-lo+1,r+lo
            if y-x>size or (y-x==size and x<start): start,size=x,y-x
    return s[start:start+size]

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
