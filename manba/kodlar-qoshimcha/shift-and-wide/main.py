# Shift-And: uzun namuna va joker
# Kirish/chiqish: s; p (a-z, ?) → moslik indekslari
# Murakkablik: O((n+m) ceil(m/W)) bit amallari, O(26 ceil(m/W)+k) xotira
import sys
def solve(a):
    s,p=a;m=len(p);mask=[0]*26;wild=0
    for j,c in enumerate(p):
        if c=='?':wild|=1<<j
        else:mask[ord(c)-97]|=1<<j
    mask=[x|wild for x in mask];d=0;ans=[]
    for i,c in enumerate(s):
        d=((d<<1)|1)&mask[ord(c)-97]
        if d&(1<<(m-1)):ans.append(str(i-m+1))
    return ' '.join(ans)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
