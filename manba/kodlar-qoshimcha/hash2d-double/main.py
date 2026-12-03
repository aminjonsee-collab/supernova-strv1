# Ikki modulli matritsa hash
# Kirish/chiqish: h w; h qator; x y; x qator → mosliklar soni
# Murakkablik: O(hw+xy) vaqt, O(hw+xy) xotira; ehtimoliy
import sys
def solve(a):
    h,w=map(int,a[0].split());s=a[1:h+1];x,y=map(int,a[h+1].split());p=a[h+2:h+2+x]
    if x>h or y>w:return '0'
    B,C=911382323,972663749; matches=None
    for M in (1000000007,1000000009):
        by=pow(B,y,M);cx=pow(C,x,M)
        def row(r):
            v=[0]
            for c in r:v.append((v[-1]*B+ord(c))%M)
            return v
        t=0
        for r in p:t=(t*C+row(r)[-1])%M
        z=[]
        for r in s:
            v=row(r);z.append([(v[j+y]-v[j]*by)%M for j in range(w-y+1)])
        ok=set()
        for j in range(w-y+1):
            v=0
            for i in range(h):
                v=(v*C+z[i][j])%M
                if i>=x:v=(v-z[i-x][j]*cx)%M
                if i+1>=x and v==t:ok.add((i-x+1,j))
        matches=ok if matches is None else matches&ok
    return str(len(matches))

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
