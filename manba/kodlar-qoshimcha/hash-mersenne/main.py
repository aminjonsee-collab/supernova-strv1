# Mersenne modulli hash (2^61−1)
# Kirish/chiqish: s; q; q ta l r x y → YES/NO (yarim ochiq)
# Murakkablik: O(n+q) vaqt va O(n) xotira; ehtimoliy
import sys
M=(1<<61)-1; B=911382323
def solve(a):
    s=a[0];h=[0];p=[1]
    for c in s:h.append((h[-1]*B+ord(c))%M);p.append(p[-1]*B%M)
    def get(l,r):return (h[r]-h[l]*p[r-l])%M
    out=[]
    for line in a[2:2+int(a[1])]:
        l,r,x,y=map(int,line.split());out.append('YES' if r-l==y-x and get(l,r)==get(x,y) else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
