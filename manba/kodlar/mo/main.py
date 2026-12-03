# Satrlarda Mo algoritmi: turli belgilar soni
# Kirish/chiqish: s; q; q ta l r [l,r) → turli belgilar soni
# Murakkablik: O((n+q) sqrt(n)+q log q) vaqt, O(q+26) xotira
# Bu vazifa uchun prefiks sanash samaraliroq; Mo algoritmini o‘rgatish uchun tanlangan.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    s=a[0];q=int(a[1]);b=max(1,int(len(s)**0.5));qs=[]
    for i,line in enumerate(a[2:2+q]):l,r=map(int,line.split());qs.append((l,r,i))
    qs.sort(key=lambda t:(t[0]//b,t[1] if (t[0]//b)%2==0 else -t[1]))
    cnt=[0]*26;ans=[0]*q;l=r=distinct=0
    def change(pos,delta):
        c=ord(s[pos])-97;old=cnt[c];cnt[c]+=delta
        return int(cnt[c]>0)-int(old>0)
    for x,y,i in qs:
        while l>x:l-=1;distinct+=change(l,1)
        while r<y:distinct+=change(r,1);r+=1
        while l<x:distinct+=change(l,-1);l+=1
        while r>y:r-=1;distinct+=change(r,-1)
        ans[i]=distinct
    return '\n'.join(map(str,ans))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
