# Hash + LCP orqali interval taqqoslash
# Kirish/chiqish: s; q; l r x y → -1/0/1
# Murakkablik: O(n+q log n) vaqt, O(n) xotira; ehtimoliy
import sys
M=(1000000007,1000000009);B=911382323
def solve(a):
    s=a[0];hs=[];ps=[]
    for mod in M:
        h=[0];p=[1]
        for c in s:h.append((h[-1]*B+ord(c))%mod);p.append(p[-1]*B%mod)
        hs.append(h);ps.append(p)
    def eq(x,y,k):return all((h[x+k]-h[x]*p[k]-h[y+k]+h[y]*p[k])%mod==0 for h,p,mod in zip(hs,ps,M))
    out=[]
    for line in a[2:2+int(a[1])]:
        l,r,x,y=map(int,line.split());lo=0;hi=min(r-l,y-x)+1
        while hi-lo>1:
            k=(lo+hi)//2
            if eq(l,x,k):lo=k
            else:hi=k
        if lo==min(r-l,y-x):v=(r-l>y-x)-(r-l<y-x)
        else:v=(s[l+lo]>s[x+lo])-(s[l+lo]<s[x+lo])
        out.append(str(v))
    return '\n'.join(out)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
