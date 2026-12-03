# Ikki o‘lchamli hash
# Kirish/chiqish: h w; h matn qatori; x y; x namuna qatori → moslik soni
# Murakkablik: O(hw+xy) vaqt, O(hw+xy) xotira; ehtimoliy
# Bitta modul, kolliziya ehtimoli mavjud; darsda ikki modulga kengaytirish kerak.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    h,w=map(int,a[0].split()); grid=a[1:h+1]; x,y=map(int,a[h+1].split()); pat=a[h+2:h+2+x]
    if x>h or y>w: return '0'
    mod=1000000007; b=911382323; c=972663749
    # Avval qator bo‘yicha, keyin ustun bo‘yicha polinom.
    def rowhash(row):
        p=[0]
        for ch in row: p.append((p[-1]*b+ord(ch))%mod)
        return p
    by=pow(b,y,mod); cx=pow(c,x,mod); target=0
    for row in pat: target=(target*c+rowhash(row)[-1])%mod
    rows=[]
    for row in grid:
        p=rowhash(row); rows.append([(p[j+y]-p[j]*by)%mod for j in range(w-y+1)])
    ans=0
    for j in range(w-y+1):
        v=0
        for i in range(h):
            v=(v*c+rows[i][j])%mod
            if i>=x: v=(v-rows[i-x][j]*cx)%mod
            if i+1>=x and v==target: ans+=1
    return str(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
