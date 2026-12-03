# Trie ustida o‘yin DP
# Kirish/chiqish: n; n so‘z → birinchi o‘yinchi yutadimi? WIN/LOSE (navbatda mavjud qirraga yurish; yurish yo‘q bo‘lsa yutqazadi)
# Murakkablik: O(L) vaqt, O(L) xotira
# So‘z tugaganida emas, qirra qolmaganida o‘yin tugaydi.
import sys
from collections import deque, Counter
from bisect import bisect_left

def solve(a):
    go=[{}]
    for s in a[1:1+int(a[0])]:
        v=0
        for c in s:
            if c not in go[v]: go[v][c]=len(go);go.append({})
            v=go[v][c]
    win=[False]*len(go)
    # Ota tugun farzandidan oldin yaratilgan; teskari tartib postorder bo‘ladi.
    for v in range(len(go)-1,-1,-1): win[v]=any(not win[u] for u in go[v].values())
    return 'WIN' if win[0] else 'LOSE'

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
