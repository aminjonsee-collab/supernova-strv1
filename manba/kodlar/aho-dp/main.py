# Aho–Corasick ustida DP
# Kirish/chiqish: n q; q ta a/b dan iborat taqiqlangan namuna → uzunligi n bo‘lgan xavfsiz a/b satrlar soni mod 1e9+7
# Murakkablik: O(26L+nV) vaqt, O(26L) xotira (V holatlar)
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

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

def solve(a):
    n,q=map(int,a[0].split());go,fail,ends,order=automaton(a[1:q+1]);bad=[False]*len(go)
    for v in ends: bad[v]=True
    for v in order: bad[v]|=bad[fail[v]]
    d=[0]*len(go);d[0]=1;mod=1000000007
    for _ in range(n):
        e=[0]*len(go)
        for v,x in enumerate(d):
            if x:
                for c in range(2):
                    u=go[v][c]
                    if not bad[u]: e[u]=(e[u]+x)%mod
        d=e
    return str(sum(d)%mod)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
