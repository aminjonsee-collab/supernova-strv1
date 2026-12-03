# Aho–Corasick: har namunaning moslik soni
# Kirish/chiqish: matn; q; q bo‘sh bo‘lmagan namuna → har biri uchun son
# Murakkablik: O(26L+n+q) vaqt, O(26L+q) xotira
# Dictionary/output havolalari bu sanash variantida kerak emas; keyingi vizualizatorda alohida.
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
    s=a[0];go,fail,ends,order=automaton(a[2:2+int(a[1])]);cnt=[0]*len(go);v=0
    for c in s: v=go[v][ord(c)-97];cnt[v]+=1
    # Failure daraxtida teskari BFS: barcha suffiks mosliklari ota holatga qo‘shiladi.
    for v in reversed(order): cnt[fail[v]]+=cnt[v]
    return '\n'.join(str(cnt[v]) for v in ends)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
