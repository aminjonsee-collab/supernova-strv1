# Trie: prefiks bo‘yicha sanash
# Kirish/chiqish: n q; n so‘z; q prefiks → har prefiksga mos so‘zlar soni (takror bilan)
# Murakkablik: O(L+Q) vaqt, O(L) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    n,q=map(int,a[0].split()); go=[{}]; cnt=[0]
    for s in a[1:n+1]:
        v=0; cnt[v]+=1
        for c in s:
            if c not in go[v]: go[v][c]=len(go); go.append({}); cnt.append(0)
            v=go[v][c]; cnt[v]+=1
    out=[]
    for s in a[n+1:n+1+q]:
        v=0
        for c in s:
            if c not in go[v]: v=-1; break
            v=go[v][c]
        out.append(str(0 if v<0 else cnt[v]))
    return '\n'.join(out)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
