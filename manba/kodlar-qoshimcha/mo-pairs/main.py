import math
# Kirish: statik satr va intervallar. Chiqish: teng juftlar soni.
# O(q log q + qB + n²/B), O(q+26) ishchi xotira.
def solve(a):
    s=a[0]; n=len(s); q=int(a[1]); B=max(1,math.isqrt(n))
    qs=[]
    for i,line in enumerate(a[2:2+q]):
        l,r=map(int,line.split());qs.append((l,r,i))
    # O‘ng ko‘rsatkich yo‘nalishi blok bo‘yicha almashadi.
    qs.sort(key=lambda x:(x[0]//B, x[1] if x[0]//B%2==0 else -x[1]))
    cnt=[0]*26; ans=[0]*q; L=R=pairs=0
    # Har o‘zgarish O(1): C(c+1,2)-C(c,2)=c.
    def add(i):
        c=ord(s[i])-97; old=cnt[c];cnt[c]+=1;return old
    def remove(i):
        c=ord(s[i])-97;cnt[c]-=1;return cnt[c]
    for l,r,i in qs:
        while L>l:
            L-=1;pairs+=add(L)
        while R<r:
            pairs+=add(R);R+=1
        # TUZOQ: oldin kengaytirish, keyin qisqartirish.
        while L<l:
            pairs-=remove(L);L+=1
        while R>r:
            R-=1;pairs-=remove(R)
        ans[i]=pairs
    return '\n'.join(map(str,ans))

if __name__ == '__main__':
    import sys
    print(solve(sys.stdin.read().splitlines()))
