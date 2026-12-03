# Main–Lorentz — siqilgan kvadratlarni sanash
# Kirish: kichik lotin harflari satri. Chiqish: kvadrat intervallar soni.
# O(n log n) vaqt, O(n) yordamchi xotira
import sys

def solve(a):
    return str(count(a[0]))

# Z[i] — i dan boshlanuvchi prefiks mosligi. O(n).
def z(s):
    a = [0]*len(s)
    l = r = 0
    for i in range(1,len(s)):
        if i < r:
            a[i] = min(r-i,a[i-l])
        while i+a[i] < len(s) and s[a[i]] == s[i+a[i]]:
            a[i] += 1
        if i+a[i] > r:
            l,r = i,i+a[i]
    return a

# Massivdan tashqarida moslik yo'q.
def at(a,i):
    return a[i] if 0 <= i < len(a) else 0

# Bir kvadratni eng kichik ajratuvchi rekursiya tugunida sanaymiz.
def count(s):
    n = len(s)
    if n < 2:
        return 0
    m = n//2
    u,v = s[:m],s[m:]
    ans = count(u)+count(v)
    ru,rv = u[::-1],v[::-1]
    z1,z2 = z(ru),z(v+'#'+u)
    z3,z4 = z(ru+'#'+rv),z(v)
    for c in range(n):
        if c < m:
            p = m-c
            a,b = at(z1,p),at(z2,len(v)+1+c)
            hi = min(p-1,a)  # Chap holatda p ning o'zi chiqariladi.
        else:
            p = c-m+1
            a,b = at(z3,n-c+m),at(z4,p)
            # z3 indeksi m+1+(n-1-c) = n+m-c.
            hi = min(p,a)
        lo = max(1,p-b)
        ans += max(0,hi-lo+1)  # Blokni ochmasdan sanaymiz.
    return ans

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines() or ['']))
