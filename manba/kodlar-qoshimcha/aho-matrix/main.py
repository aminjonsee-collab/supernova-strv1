# Aho–Corasick — matritsa darajalash
# Kirish/chiqish: n q (0 ≤ n ≤ 10^18); q bo‘sh bo‘lmagan a/b namuna; V ≤ 80 → xavfsiz satrlar soni mod 10^9+7
# O(26L+V³ log(n+1)) vaqt, O(V²) xotira
import sys
from collections import deque

def automaton(patterns):
    # Trie, failure va to‘liq o‘tishlar. O(26L).
    go=[[0]*26]; fail=[0]; ends=[]
    for p in patterns:
        v=0
        for ch in p:
            c=ord(ch)-97
            if not go[v][c]: go[v][c]=len(go);go.append([0]*26);fail.append(0)
            v=go[v][c]
        ends.append(v)
    q=deque(v for v in go[0] if v); order=[]
    while q:
        v=q.popleft();order.append(v)
        for c in range(26):
            u=go[v][c]
            if u: fail[u]=go[fail[v]][c];q.append(u)
            else: go[v][c]=go[fail[v]][c]
    return go,fail,ends,order

# Kirish: stdin qatorlari; chiqish: javob satri. Murakkablik yuqorida.
def solve(a):
    n,q = map(int,a[0].split())
    go,fail,ends,order = automaton(a[1:q+1])
    vcount = len(go)
    bad = [False]*vcount
    for v in ends: bad[v]=True
    for v in order: bad[v] |= bad[fail[v]]
    mod=1000000007
    mat=[[0]*vcount for _ in range(vcount)]
    for v in range(vcount):
        if not bad[v]:
            for u in go[v][:2]:
                if not bad[u]: mat[v][u]+=1
    # Vektor satr ko‘rinishida; ikkita harf bitta holatga olib borishi mumkin.
    d=[0]*vcount;d[0]=1
    while n:
        if n&1:
            d=[sum(d[i]*mat[i][j] for i in range(vcount))%mod for j in range(vcount)]
        n//=2
        if n:
            mat=[[sum(mat[i][k]*mat[k][j] for k in range(vcount))%mod for j in range(vcount)] for i in range(vcount)]
    return str(sum(d)%mod)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
